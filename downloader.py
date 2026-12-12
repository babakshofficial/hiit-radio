import os
import re
import time
import threading
import subprocess
import tempfile
import sys
import yt_dlp
import logging
import asyncio
import json
import difflib
from mutagen.mp3 import MP3 as MutagenMP3
from mutagen.id3 import ID3, TIT2, TPE1, TALB, APIC, USLT, SYLT, TXXX
import requests
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import io

from metadata import score_query_coverage, strip_featured_credit
from url_safety import YTDLP_ALLOWED_EXTRACTORS, find_direct_media_url, find_youtube_url
import jobs
import messages as msg

logger = logging.getLogger(__name__)

QUALITIES = ("128", "192", "256", "320", "original")
DEFAULT_QUALITY = "256"

# Soft signals that a YouTube cookie jar was exported while signed in.
_YT_AUTH_COOKIE_NAMES = (
    "LOGIN_INFO",
    "SAPISID",
    "APISID",
    "__Secure-1PAPISID",
    "__Secure-3PAPISID",
)
# Session cookies yt-dlp needs to pass the bot check (any one is enough).
_YT_SESSION_COOKIE_NAMES = (
    "SID",
    "__Secure-1PSID",
    "__Secure-3PSID",
)
# Exports keep only these sites; a browser jar holds every other logged-in session too.
_COOKIE_DOMAINS = (
    "youtube.com", "youtu.be", "youtube-nocookie.com", "ytimg.com",
    "google.com", "googlevideo.com", "soundcloud.com",
)
# Legacy tuple kept for messages that reference the old combined list.
_YT_AUTH_HINT_NAMES = _YT_AUTH_COOKIE_NAMES

# Clients for requests without cookies, the default. Measured in Nov 2026 through the
# production proxy: android and mweb worked; ios, tv, web and web_safari mostly did not.
_YT_ANON_CLIENTS = ["android", "mweb"]
# Clients for the optional cookie fallback. android ignores cookies, so it only helps
# for formats; web_safari + ejs:github handle the authenticated requests.
_YT_PLAYER_CLIENTS = ["android", "ios", "web", "web_safari", "tv"]
# Prefer short, widely available videos for live auth probes.
_DEFAULT_PROBE_URLS = (
    "https://www.youtube.com/watch?v=BaW_jenozKc",
    "https://www.youtube.com/watch?v=jNQXAC9IVRw",
)

# Representative music video for health / auth checks (override via YTDLP_HEALTH_PROBE_URL).
_HEALTH_PROBE_URL = os.getenv(
    "YTDLP_HEALTH_PROBE_URL",
    "https://www.youtube.com/watch?v=MO4cP8zsgY0",
).strip()


def _probe_urls():
    explicit = os.getenv("YTDLP_PROBE_URL", "").strip()
    if explicit:
        return (explicit,)
    extra = os.getenv("YTDLP_PROBE_URLS", "").strip()
    if extra:
        return tuple(u.strip() for u in extra.split(",") if u.strip())
    return _DEFAULT_PROBE_URLS


_YT_PROBE_URL = _DEFAULT_PROBE_URLS[-1]  # legacy single-URL callers
_MAX_ALTERNATIVE_SECONDS = 20 * 60
_ALTERNATIVE_SOUNDCLOUD_SLOTS = 2
_PROBE_TTL_SEC = 600
_PROBE_CACHE = {"monotonic": 0.0, "ok": False, "detail": ""}
# Chrome cookie DB + keyring decrypt fails when multiple yt-dlp instances run at once.
_YTDLP_LOCK = threading.Lock()
_ACTIVE_DOWNLOADS = 0


def downloads_in_progress():
    return _ACTIVE_DOWNLOADS > 0


_BROWSER_RETRY_DELAYS = (2, 6, 15)


def _kill_proc(proc):
    try:
        proc.kill()
    except Exception:
        pass
    try:
        proc.wait(timeout=3)
    except Exception:
        pass


def _run_interruptible(cmd, *, env, cwd, timeout, cancel_check=None, user_id=None):
    """Run ``cmd``; kill it if ``cancel_check()`` becomes true.

    Returns ``(returncode, stdout, stderr, cancelled)``.
    """
    proc = subprocess.Popen(
        cmd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        cwd=cwd,
    )
    jobs.register_proc(user_id, proc)
    deadline = time.monotonic() + float(timeout)
    stdout = stderr = ""
    try:
        while True:
            if (cancel_check and cancel_check()) or jobs.abort_requested(user_id):
                _kill_proc(proc)
                try:
                    stdout, stderr = proc.communicate(timeout=5)
                except Exception:
                    pass
                return -9, stdout or "", stderr or "", True
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                _kill_proc(proc)
                try:
                    stdout, stderr = proc.communicate(timeout=5)
                except Exception:
                    pass
                raise subprocess.TimeoutExpired(
                    cmd, timeout, output=stdout, stderr=stderr,
                )
            try:
                stdout, stderr = proc.communicate(timeout=min(0.2, remaining))
                return proc.returncode, stdout or "", stderr or "", False
            except subprocess.TimeoutExpired:
                continue
    except subprocess.TimeoutExpired:
        raise
    except Exception:
        _kill_proc(proc)
        raise
    finally:
        jobs.unregister_proc(user_id, proc)


def _lock_or_cancel(cancel_check, poll=0.15):
    """Acquire ``_YTDLP_LOCK`` unless cancel is requested while waiting."""
    while True:
        if cancel_check and cancel_check():
            return False
        if _YTDLP_LOCK.acquire(timeout=poll):
            return True


async def _await_interruptible(loop, fn, cancel_check, poll=0.2):
    """Run ``fn`` in a thread; stop waiting as soon as cancel is requested.

    Returns ``(result, cancelled)``. The worker thread may still finish later.
    """
    fut = loop.run_in_executor(None, fn)
    while not fut.done():
        if cancel_check and cancel_check():
            return None, True
        try:
            await asyncio.wait_for(asyncio.shield(fut), timeout=poll)
        except asyncio.TimeoutError:
            continue
    return fut.result(), False


def _deno_js_runtimes():
    """Return yt-dlp ``js_runtimes`` config pointing at deno when installed."""
    explicit = os.getenv("YTDLP_DENO_PATH", "").strip()
    if explicit:
        return {"deno": {"path": explicit}}
    deno = os.path.expanduser("~/.deno/bin/deno")
    if os.path.isfile(deno) and os.access(deno, os.X_OK):
        return {"deno": {"path": deno}}
    return {"deno": {}}


def _info_has_formats(info):
    if not info:
        return False
    if info.get("url"):
        return True
    formats = info.get("formats") or []
    return any(f.get("vcodec") != "none" or f.get("acodec") != "none" for f in formats)


def _is_bot_check_error(exc):
    err = str(exc).lower()
    return "confirm you're not a bot" in err or "sign in to confirm" in err


def _is_format_error(exc_or_text):
    err = str(exc_or_text or "").lower()
    return (
        "format is not available" in err
        or "no video formats" in err
        or "probe_no_formats" in err
    )


def _anonymous_failure_may_need_cookies(exc_or_text):
    """True when a cookieless attempt was refused in a way cookies could fix.

    Network errors and removed videos are excluded: retrying them with cookies
    would expose the account for nothing.
    """
    err = str(exc_or_text or "").lower()
    return (
        _is_bot_check_error(err)
        or _is_format_error(err)
        or "members-only" in err
        or "members only" in err
        or "join this channel" in err
    )


def _is_network_probe_error(exc_or_text):
    """SSL/proxy/transport failures — cookies are irrelevant; fail fast."""
    err = str(exc_or_text or "").lower()
    needles = (
        "ssl:",
        "wrong_version_number",
        "certificate",
        "connection reset",
        "connection aborted",
        "connection refused",
        "network is unreachable",
        "name or service not known",
        "temporary failure in name resolution",
        "timed out",
        "timeout after",
        "proxyerror",
        "tunnel connection failed",
    )
    return any(n in err for n in needles)


def invalidate_youtube_auth_probe():
    """Clear cached live YouTube auth probe (e.g. after cookies.txt upload)."""
    _PROBE_CACHE["monotonic"] = 0.0


def _ensure_youtube_session_env():
    """Ensure GNOME keyring vars exist (systemd does not inherit the desktop session)."""
    uid = os.getuid()
    runtime = f"/run/user/{uid}"
    if os.path.isdir(runtime):
        os.environ.setdefault("XDG_RUNTIME_DIR", runtime)
        bus = f"{runtime}/bus"
        if os.path.exists(bus):
            os.environ.setdefault("DBUS_SESSION_BUS_ADDRESS", f"unix:path={bus}")
        keyring = f"{runtime}/keyring/ssh"
        if os.path.exists(keyring):
            os.environ["SSH_AUTH_SOCK"] = keyring
    os.environ.setdefault("DISPLAY", ":0")
    xauth = os.path.expanduser("~/.Xauthority")
    if os.path.exists(xauth):
        os.environ.setdefault("XAUTHORITY", xauth)
    # secretstorage needs a desktop id to unlock Chrome v11 cookies; without this,
    # systemd workers see dbus+keyring paths but decrypt fails → YouTube bot_check.
    os.environ.setdefault("XDG_CURRENT_DESKTOP", "ubuntu:GNOME")
    os.environ.setdefault("LANG", "en_US.UTF-8")


def parse_cookie_jar(text):
    """Map cookie name -> value for non-empty entries of a Netscape cookie jar."""
    values_by_name = {}
    for line in (text or "").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 7:
            continue
        name, value = parts[5], parts[6]
        if value:
            values_by_name[name] = value
    return values_by_name


def cookie_jar_status(text):
    """Return ``(ok, detail)`` for a cookie jar's logged-in YouTube session.

    Requires at least one session cookie (SID / __Secure-*PSID) and one auth
    cookie (SAPISID / APISID / __Secure-*PAPISID / LOGIN_INFO). Modern Chrome
    exports often only include __Secure-3PSID + __Secure-3PAPISID.
    """
    values_by_name = parse_cookie_jar(text)
    if not values_by_name:
        return False, "no cookies found (expected tab-separated Netscape format)"
    has_session = any(name in values_by_name for name in _YT_SESSION_COOKIE_NAMES)
    has_auth = any(name in values_by_name for name in _YT_AUTH_COOKIE_NAMES)
    missing = []
    if not has_session:
        missing.append("SID/__Secure-*PSID")
    if not has_auth:
        missing.append("SAPISID/APISID/__Secure-*PAPISID/LOGIN_INFO")
    if missing:
        return False, "missing or empty: " + ", ".join(missing)
    return True, f"{len(values_by_name)} cookies, YouTube session present"


def filter_cookie_jar(text):
    """Keep only cookies yt-dlp needs; drop every other site in a browser export."""
    kept = []
    for line in (text or "").splitlines():
        stripped = line.strip()
        is_cookie = bool(stripped) and (
            not stripped.startswith("#") or stripped.startswith("#HttpOnly_")
        )
        if is_cookie:
            domain = stripped.split("\t", 1)[0].removeprefix("#HttpOnly_").lstrip(".").lower()
            if not any(
                domain == allowed or domain.endswith(f".{allowed}")
                for allowed in _COOKIE_DOMAINS
            ):
                continue
        kept.append(line)
    return "\n".join(kept) + "\n"


def write_private_file(path, data):
    """Atomically replace ``path`` with owner-only ``data`` (str or bytes)."""
    payload = data.encode("utf-8") if isinstance(data, str) else data
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp_path = tempfile.mkstemp(prefix=".tmp-private-", dir=directory)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(payload)
        os.chmod(tmp_path, 0o600)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def _cookies_look_authenticated(cookies_path):
    """Return True if cookies.txt has a usable logged-in YouTube session."""
    try:
        with open(cookies_path, "r", encoding="utf-8", errors="ignore") as f:
            ok, _detail = cookie_jar_status(f.read())
        return ok
    except OSError:
        return False


def _primary_artist(artist):
    """First credited artist for search queries (before feat/comma clutter)."""
    if not artist:
        return ""
    name = re.split(r'[,]|(?:\s+(?:feat\.?|ft\.?)\s+)', artist, maxsplit=1, flags=re.I)[0]
    return name.strip()


def _lead_artist(artist):
    """First name in an ``A & B`` credit. Search queries still use the full primary."""
    return re.split(r"\s+&\s+", _primary_artist(artist), maxsplit=1)[0].strip()


def _coverage_query(query, artist):
    """Coverage text without feat. credits or ``&`` collaborators after the lead."""
    lead = _lead_artist(artist)
    text = strip_featured_credit(query, lead)
    if lead:
        text = re.sub(
            rf"({re.escape(lead)})(?:\s+&\s+.+)$",
            r"\1",
            text,
            count=1,
            flags=re.IGNORECASE,
        )
    return re.sub(r"\s+", " ", text).strip()


def _token_title_similarity(expected, actual):
    """Fraction of significant title words found in the candidate (0-100)."""
    expected_norm = re.sub(r'["\'’‘`´ʻʼ“”]', '', (expected or "")).lower()
    words = [w for w in re.findall(r'\w+', expected_norm) if len(w) > 3]
    if not words:
        return 0.0
    actual_norm = re.sub(r'["\'’‘`´ʻʼ“”]', '', (actual or "")).lower()
    matched = sum(1 for w in words if w in actual_norm)
    return (matched / len(words)) * 100.0


_NOISE_PATTERNS = (
    r'\blive\b', r'\bcover\b', r'\bkaraoke\b', r'\bsped\s*up\b', r'\bslowed\b',
    r'\bnightcore\b', r'#shorts\b', r'\breaction\b', r'\binstrumental\b',
    r'\bremake\b', r'\bmashup\b', r'\b8d\s*audio\b', r'\b432\s*hertz\b',
    r'\bremix(?:es|ed)?\b', r'\bflip\b', r'\bbootleg\b', r'\brework\b', r'\bvip\b',
    r'\bextended(?:\s+mix)?\b', r'\bclub\s*mix\b', r'\bradio\s*edit\b',
)

_VERSION_GROUP_HINT = re.compile(
    r'\b(?:remix(?:es|ed)?|rework|edit|bootleg|vip|version|extended|'
    r'club\s*mix|radio\s*edit|dub(?:\s*mix)?|acoustic|instrumental)\b',
    re.I,
)
_VERSION_SKIP_WORDS = frozenset({
    "the", "a", "an", "and", "of", "by", "feat", "ft", "featuring",
    "official", "audio", "video", "lyrics", "music", "from", "with",
})


def _required_version_tokens(title):
    """Significant words from remix/edit/version brackets that a candidate must include.

    Example: ``ghost (feat. HUMAN) [Alex Wann Remix]`` → ``{alex, wann, remix}``.
    Without this, an original (non-remix) upload can score high on shared title/artist
    tokens and pass coverage gates.
    """
    required = set()
    for m in re.finditer(r'[\(\[]([^\)\]]+)[\)\]]', title or ""):
        group = m.group(1).strip()
        if not _VERSION_GROUP_HINT.search(group):
            continue
        for w in re.findall(r"[a-z0-9]+", group.lower()):
            if len(w) < 3 or w in _VERSION_SKIP_WORDS:
                continue
            required.add(w)
    return required


def _version_tokens_satisfied(required, haystack):
    """True if every required version token appears in the candidate haystack."""
    if not required:
        return True
    hay = (haystack or "").lower()
    for tok in required:
        if tok in ("remix", "remixes", "remixed"):
            if not re.search(r"\bremix", hay):
                return False
            continue
        if tok in ("edit", "edits"):
            if not re.search(r"\bedit", hay):
                return False
            continue
        if tok not in hay:
            return False
    return True


def _has_noise(text, expected_title=""):
    """True if candidate title looks like junk the user didn't ask for."""
    hay = (text or "").lower()
    expected = (expected_title or "").lower()
    for pat in _NOISE_PATTERNS:
        if re.search(pat, hay, re.I) and not re.search(pat, expected, re.I):
            return True
    return False


def _significant_title_tokens(title):
    """Title words used for hard match checks (skip tiny/stop words)."""
    stop = {
        "the", "a", "an", "and", "of", "or", "to", "feat", "ft", "featuring",
        "with", "vs", "official", "audio", "video", "lyrics", "music",
    }
    cleaned = re.sub(r'["\'’‘`´ʻʼ“”]', '', (title or "")).lower()
    return [
        w for w in re.findall(r"[a-z0-9]+", cleaned)
        if len(w) >= 2 and w not in stop
    ]


def _title_tokens_present(expected_title, haystack, min_ratio=0.7):
    """Fraction of expected title tokens found in haystack; True if enough match."""
    tokens = _significant_title_tokens(expected_title)
    if not tokens:
        return True
    hay = re.sub(r'["\'’‘`´ʻʼ“”]', '', (haystack or "")).lower()
    # Short titles (Echo, Stay): require whole-word presence.
    if len(tokens) == 1 and len(tokens[0]) <= 5:
        return bool(re.search(rf"\b{re.escape(tokens[0])}\b", hay))
    hay_tokens = set(re.findall(r"[a-z0-9]+", hay))
    hits = sum(1 for t in tokens if t in hay_tokens or t in hay)
    return (hits / len(tokens)) >= min_ratio


def _uploader_artist_match(expected_artist, uploader):
    """Sequence similarity between uploader/channel name and expected artist."""
    if not (expected_artist or "").strip():
        return 100.0
    up = (uploader or "").lower()
    if not up:
        return 0.0
    _norm = lambda s: re.sub(r'["\'’‘`´ʻʼ“”]', '', (s or "")).lower()
    up_norm = _norm(up)
    scores = [
        difflib.SequenceMatcher(None, up_norm, _norm(expected_artist)).ratio() * 100,
    ]
    for name in (_primary_artist(expected_artist), _lead_artist(expected_artist)):
        if name:
            scores.append(difflib.SequenceMatcher(None, up_norm, _norm(name)).ratio() * 100)
    return max(scores)


def _title_artist_credit(raw_title, expected_artist):
    """Match an ``Artist - Song`` prefix to the expected artist (0-100).

    Label uploads use this layout while the channel is the label. A title with
    no artist prefix returns 0, so a similar channel name still fails.
    """
    if not (raw_title or "").strip() or not (expected_artist or "").strip():
        return 0.0
    parts = re.split(r"\s*[-–—]\s*", raw_title, maxsplit=1)
    if len(parts) != 2 or not parts[0].strip() or not parts[1].strip():
        return 0.0
    left = parts[0].strip()
    expected = expected_artist.strip()
    _norm = lambda s: re.sub(r'["\'’‘`´ʻʼ“”]', '', (s or "")).lower()
    left_norm = _norm(left)
    scores = [
        difflib.SequenceMatcher(None, left_norm, _norm(expected)).ratio() * 100,
    ]
    lead = _lead_artist(expected)
    if lead:
        scores.append(difflib.SequenceMatcher(None, left_norm, _norm(lead)).ratio() * 100)
        scores.append(
            difflib.SequenceMatcher(None, _norm(_lead_artist(left)), _norm(lead)).ratio() * 100
        )
    return max(scores)


def _artist_presence(expected_artist, raw_title, uploader):
    """How clearly the credited artist appears in title/uploader (0-100)."""
    if not (expected_artist or "").strip():
        return 100.0
    uploader_match = _uploader_artist_match(expected_artist, uploader)
    primary = _primary_artist(expected_artist)
    title_hay = (raw_title or "").lower()
    title_scores = [uploader_match]
    if primary and primary.lower() in title_hay:
        title_scores.append(75.0)
    art_tokens = [
        w for w in re.findall(r"[a-z0-9]+", expected_artist.lower())
        if len(w) >= 3 and w not in {"the", "and", "feat", "featuring"}
    ]
    if art_tokens:
        hits = sum(1 for t in art_tokens if t in title_hay)
        title_scores.append(100.0 * hits / len(art_tokens))
    title_scores.append(score_query_coverage(expected_artist, raw_title, uploader))
    title_best = max(title_scores) if title_scores else 0.0
    # Title credits alone must not outweigh a mismatched uploader (remix accounts).
    if uploader_match >= 55:
        return max(uploader_match, title_best)
    return max(uploader_match, min(title_best, 55.0))


def _candidate_url(video, source_label="YouTube"):
    url = (
        video.get("webpage_url")
        or video.get("permalink_url")
        or video.get("url")
    )
    if url and str(url).startswith("http"):
        return url
    vid = video.get("id")
    if not vid:
        return None
    if source_label == "SoundCloud":
        # Flat scsearch results sometimes only expose a numeric/track id.
        return None
    return f"https://www.youtube.com/watch?v={vid}"


def _no_candidate_code(
    *,
    nothing_scored,
    catalog_identified,
    saw_raw_results,
    saw_search_error,
    saw_bot_check,
):
    """Code when the download queue is empty.

    ``not_available`` means nothing was indexed (or a catalog track had no
    eligible candidate). ``no_match`` means results existed but none were
    close enough for the query.
    """
    if saw_bot_check:
        return "bot_check"
    if nothing_scored and (
        catalog_identified or (not saw_raw_results and not saw_search_error)
    ):
        return "not_available"
    return "no_match"


def _strip_track_noise(title):
    """Remove common YouTube junk from a track title for clean tags."""
    if not title:
        return ""
    cleaned = title
    cleaned = re.sub(
        r'\s*[\(\[][^)\]]*(?:official|audio|lyrics|video|hd|hq|4k|visuali[sz]er|'
        r'topic|music\s*video|lyric\s*video|audio\s*only)[^)\]]*[\)\]]',
        '',
        cleaned,
        flags=re.I,
    )
    cleaned = re.sub(r'\s*\|\s*.*$', '', cleaned)
    cleaned = re.sub(r'\s{2,}', ' ', cleaned).strip(" -\u2013\u2014|")
    return cleaned.strip()


def _side_has(name, side):
    """True when the (primary) artist ``name`` appears in one side of 'A - B'."""
    head = re.split(
        r"\s*(?:&|,|/|\bfeat\.?|\bft\.?|\bx\b|\band\b|\bwith\b)\s*",
        (name or "").lower(), maxsplit=1,
    )[0]
    primary = re.sub(r"[^\w]+", " ", head).strip()
    got = " " + re.sub(r"[^\w]+", " ", side.lower()).strip() + " "
    return bool(primary) and f" {primary} " in got


def _parse_source_track_name(video, expected_artist=""):
    """Parse YouTube/SoundCloud result into clean (title, artist).

    Prefer ``Title - Artist`` / ``Artist - Title`` in the video title, fall back
    to cleaned title + uploader/channel. Which side is the artist is decided by
    the uploader name, then by ``expected_artist`` (what we were looking for),
    and only then by the ``Title - Artist`` default.
    """
    raw = (video.get("title") or "").strip()
    uploader = (video.get("uploader") or video.get("channel") or "").strip()
    uploader = re.sub(r'\s*-\s*Topic\s*$', '', uploader, flags=re.I)
    uploader = re.sub(r'VEVO\s*$', '', uploader, flags=re.I).strip()

    title, artist = raw, uploader
    for sep in (" - ", " – ", " — ", " | "):
        if sep in raw:
            left, right = raw.split(sep, 1)
            left, right = left.strip(), right.strip()
            if left and right:
                # Prefer the side that looks like the song when uploader matches one side.
                up_l = uploader.lower()
                if up_l and up_l in right.lower():
                    title, artist = left, right
                elif up_l and up_l in left.lower():
                    title, artist = right, left
                elif _side_has(expected_artist, left) and not _side_has(expected_artist, right):
                    title, artist = right, left
                elif _side_has(expected_artist, right) and not _side_has(expected_artist, left):
                    title, artist = left, right
                else:
                    # Default chat/YouTube pattern: Title - Artist
                    title, artist = left, right
                break

    title = _strip_track_noise(title) or _strip_track_noise(raw) or raw
    artist = _strip_track_noise(artist) or uploader
    # If artist still empty/generic, keep uploader
    if not artist or artist.lower() in {"various artists", "topic"}:
        artist = uploader or artist
    return title, artist


def _video_thumbnail_url(video):
    """Best available thumbnail URL from a yt-dlp flat or full result."""
    thumb = video.get("thumbnail")
    if thumb:
        return thumb
    thumbs = video.get("thumbnails") or []
    if thumbs:
        best = max(thumbs, key=lambda t: (t.get("height") or 0) * (t.get("width") or 0))
        url = best.get("url")
        if url:
            return url
    vid = video.get("id")
    if vid and not str(vid).startswith("http"):
        return f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    return None


# Subtle rounded corners on album art before the white border (see _process_cover_artwork).
COVER_ART_CORNER_RADIUS_RATIO = 0.02
COVER_ART_CORNER_RADIUS_MIN_PX = 4
# Logo placement: margin from bottom-right of the 600×600 cover (px).
COVER_LOGO_MARGIN_RIGHT = 30
COVER_LOGO_MARGIN_BOTTOM = 30


class MusicDownloader:
    def __init__(self, download_dir="downloads"):
        self.download_dir = download_dir
        if not os.path.exists(self.download_dir):
            os.makedirs(self.download_dir)
        self.cookies_path = os.getenv(
            "YTDLP_COOKIES",
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "cookies.txt"),
        )
        self.cookies_from_browser = os.getenv("YTDLP_COOKIES_FROM_BROWSER", "").strip()
        _ensure_youtube_session_env()
        if self.cookies_from_browser and not os.getenv("DBUS_SESSION_BUS_ADDRESS"):
            logger.warning(
                "DBUS_SESSION_BUS_ADDRESS is unset — Chrome cookie decryption will fail. "
                "Ensure hiit-radio-stack.sh exports the user session (logged-in desktop required)."
            )
        elif self.cookies_from_browser and not os.getenv("SSH_AUTH_SOCK"):
            logger.warning(
                "SSH_AUTH_SOCK is unset — GNOME keyring may be unreachable and Chrome "
                "cookie decryption can fail under systemd."
            )

        self.logo_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "hiit-radio.png"
        )
        self._logo_base = None
        try:
            if os.path.exists(self.logo_path):
                self._logo_base = Image.open(self.logo_path).convert("RGBA")
        except Exception:
            # Artwork will gracefully fall back to "no logo" if the file is missing/broken.
            self._logo_base = None

    def _with_ydl(self, opts, *, lock=True):
        """Serialize yt-dlp — Chrome cookie decrypt is not safe concurrently."""
        class _YtdlCtx:
            def __enter__(ctx_self):
                _ensure_youtube_session_env()
                ctx_self._locked = bool(lock)
                if ctx_self._locked:
                    _YTDLP_LOCK.acquire()
                ctx_self._ydl = yt_dlp.YoutubeDL(opts)
                ctx_self._ydl.__enter__()
                return ctx_self._ydl

            def __exit__(ctx_self, exc_type, exc, tb):
                try:
                    return ctx_self._ydl.__exit__(exc_type, exc, tb)
                finally:
                    if ctx_self._locked:
                        _YTDLP_LOCK.release()

        return _YtdlCtx()

    def _make_dynamic_logo(self):
        """Return logo with a thin white outline around letter edges."""
        if self._logo_base is None:
            return None
        logo = self._logo_base.copy().convert("RGBA")
        w, h = logo.size
        if w <= 0 or h <= 0:
            return None

        alpha = logo.getchannel("A")
        # Thin outer rim following the glyph silhouette.
        expanded = alpha.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MaxFilter(3))
        ring = ImageChops.subtract(expanded, alpha)
        ring = ring.point(lambda v: 255 if v >= 40 else 0)

        stroke = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        stroke.paste((255, 255, 255, 220), mask=ring)
        stroke = stroke.filter(ImageFilter.GaussianBlur(radius=0.45))
        return Image.alpha_composite(stroke, logo)

    def _browser_auth_tuple(self):
        spec = self.cookies_from_browser.strip() if self.cookies_from_browser else ""
        if not spec:
            return None
        parts = spec.split(":", 1)
        browser = parts[0].strip()
        profile = parts[1].strip() if len(parts) > 1 and parts[1].strip() else None
        return (browser, profile, None, None)

    def _browser_spec_tuple(self, browser_spec=None):
        spec = (
            browser_spec
            or self.cookies_from_browser
            or os.getenv("YTDLP_AUTO_BROWSER", "chrome")
        ).strip()
        if not spec:
            return None
        parts = spec.split(":", 1)
        browser = parts[0].strip()
        profile = parts[1].strip() if len(parts) > 1 and parts[1].strip() else None
        return (browser, profile, None, None)

    def _refresh_cookies_impl(self, browser_spec=None):
        """Export Chrome cookies to cookies.txt (call from a clean subprocess only)."""
        browser = self._browser_spec_tuple(browser_spec)
        if not browser:
            return False, "no browser configured"

        os.makedirs(os.path.dirname(os.path.abspath(self.cookies_path)), exist_ok=True)
        opts = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
            "ignore_no_formats_error": True,
            "cookiesfrombrowser": browser,
            "cookiefile": self.cookies_path,
            "remote_components": ["ejs:github"],
            "js_runtimes": _deno_js_runtimes(),
            "socket_timeout": 45,
            "extractor_args": {"youtube": {"player_client": list(_YT_PLAYER_CLIENTS)}},
        }
        ytdlp_log = logging.getLogger("yt_dlp")
        prev_level = ytdlp_log.level
        ytdlp_log.setLevel(logging.CRITICAL)
        last_err = None
        try:
            for attempt in range(2):
                try:
                    with self._with_ydl(opts) as ydl:
                        ydl.extract_info(_HEALTH_PROBE_URL or _YT_PROBE_URL, download=False)
                    last_err = None
                    break
                except Exception as exc:
                    last_err = exc
                    if attempt < 1:
                        time.sleep(2)
        finally:
            ytdlp_log.setLevel(prev_level)

        try:
            with open(self.cookies_path, "r", encoding="utf-8", errors="ignore") as f:
                filtered = filter_cookie_jar(f.read())
            write_private_file(self.cookies_path, filtered)
            jar_ok, jar_detail = cookie_jar_status(filtered)
            if jar_ok:
                return True, f"exported cookies.txt — {jar_detail}"
        except OSError:
            pass

        if last_err is not None and _is_bot_check_error(last_err):
            return False, "bot_check during cookie export"
        if last_err is not None:
            return False, str(last_err)[:500]
        return False, "cookie export produced no authenticated session"

    def refresh_cookies_from_browser(self, browser_spec=None):
        """Export fresh cookies via an isolated worker subprocess."""
        ok, detail = self._run_cookie_refresh_worker(browser_spec)
        invalidate_youtube_auth_probe()
        return ok, detail

    def _run_cookie_refresh_worker(self, browser_spec=None):
        """Refresh cookies.txt in a subprocess worker."""
        _ensure_youtube_session_env()
        root = os.path.dirname(os.path.abspath(__file__))
        worker = os.path.join(root, "scripts", "yt_download_worker.py")
        env = os.environ.copy()
        deno_bin = os.path.expanduser("~/.deno/bin")
        venv_bin = os.path.join(root, ".venv", "bin")
        env["PATH"] = f"{deno_bin}:{venv_bin}:" + env.get("PATH", "")
        cmd = [sys.executable, worker, "--refresh-cookies"]
        if browser_spec:
            cmd.extend(["--browser", browser_spec])
        with _YTDLP_LOCK:
            completed = subprocess.run(
                cmd,
                env=env,
                capture_output=True,
                text=True,
                timeout=120,
                cwd=root,
            )
        for line in (completed.stdout or "").splitlines():
            if line.startswith("yt_worker ") or line.startswith("REFRESH_"):
                logger.info("%s", line)
        if completed.returncode == 0:
            detail = ""
            for line in (completed.stdout or "").splitlines():
                if line.startswith("REFRESH_OK "):
                    detail = line[len("REFRESH_OK "):]
            return True, detail or "browser cookies exported"
        err = (completed.stderr or completed.stdout or "").strip()
        return False, err[:500] or "cookie refresh worker failed"

    def _apply_auth(self, ydl_opts, auth="none"):
        """Attach the requested credentials to yt-dlp options.

        Only the worker's fallback passes anything but ``none``. ``browser`` reads
        Chrome's cookie DB, so it must stay out of the long-lived bot process.
        """
        ydl_opts.setdefault("remote_components", ["ejs:github"])
        ydl_opts.setdefault("js_runtimes", _deno_js_runtimes())
        if auth == "browser":
            browser = self._browser_auth_tuple()
            if browser:
                ydl_opts["cookiesfrombrowser"] = browser
                logger.info("Using YouTube cookies from browser: %s", self.cookies_from_browser)
        elif auth == "cookiefile":
            ydl_opts["cookiefile"] = self.cookies_path
            logger.info("Using YouTube cookies from %s", self.cookies_path)
        return ydl_opts

    def probe_youtube_auth(self, force=False):
        """Live yt-dlp probe with format extraction; cached for ``_PROBE_TTL_SEC``."""
        now = time.monotonic()
        if not force and now - _PROBE_CACHE["monotonic"] < _PROBE_TTL_SEC:
            return _PROBE_CACHE["ok"], _PROBE_CACHE["detail"]

        ok, detail = self._probe_youtube_subprocess(thorough=force)
        _PROBE_CACHE.update(monotonic=now, ok=ok, detail=detail)
        return ok, detail

    def ensure_youtube_ready(self, refresh=False):
        """Verify YouTube can extract formats; optionally refresh browser cookies first."""
        if refresh and self.cookies_from_browser:
            ok, detail = self.refresh_cookies_from_browser()
            logger.info("YouTube cookie refresh before download: ok=%s detail=%s", ok, detail)
            invalidate_youtube_auth_probe()
        return self.probe_youtube_auth(force=True)

    def youtube_auth_ok(self):
        """True when yt-dlp can pass YouTube's bot check (live probe)."""
        ok, _detail = self.probe_youtube_auth()
        return ok

    def _build_ydl_opts(
        self, output_template, progress_hooks=None, quality=DEFAULT_QUALITY,
        player_clients=None, auth="none",
    ):
        """Build yt-dlp options for the final audio download."""
        clients = player_clients or list(
            _YT_ANON_CLIENTS if auth == "none" else _YT_PLAYER_CLIENTS
        )
        ydl_opts = {
            # Prefer progressive audio; fall back broadly so android/ios clients work.
            'format': 'bestaudio/best/bestaudio*/best*',
            'outtmpl': output_template,
            'quiet': True,
            'no_warnings': True,
            'socket_timeout': 30,
            'retries': 3,
            'fragment_retries': 3,
            'http_headers': {
                'User-Agent': (
                    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                    'AppleWebKit/537.36 (KHTML, like Gecko) '
                    'Chrome/131.0.0.0 Safari/537.36'
                ),
            },
            'sleep_interval': 0,
            'max_sleep_interval': 0,
            'noplaylist': True,
            'allowed_extractors': YTDLP_ALLOWED_EXTRACTORS,
            'extractor_args': {
                'youtube': {
                    'player_client': clients,
                }
            },
        }
        if quality != "original":
            ydl_opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': str(quality),
            }]
        if progress_hooks:
            ydl_opts['progress_hooks'] = list(progress_hooks)
        return self._apply_auth(ydl_opts, auth)

    def _youtube_subprocess_attempts(self):
        """Auth modes for YouTube downloads: no cookies, then any configured fallback."""
        attempts = ["none"]
        if _cookies_look_authenticated(self.cookies_path):
            attempts.append("cookiefile")
        if self.cookies_from_browser:
            attempts.append("browser")
        return attempts

    def _probe_auth_attempts(self):
        """Health probe order. Reads Chrome only when no exported jar can stand in."""
        attempts = self._youtube_subprocess_attempts()
        return attempts[:2]

    def _probe_worker_timeout(self, auth):
        """Keep probes short — longer timeouts only make startup slower."""
        custom = os.getenv("YTDLP_PROBE_TIMEOUT", "").strip()
        if custom.isdigit():
            return max(8, min(int(custom), 45))
        return 25 if auth == "browser" else 20

    def _run_youtube_worker(
        self, url, *, probe=False, output_template="", quality=DEFAULT_QUALITY,
        cancel_check=None, user_id=None, auth_modes=None,
    ):
        """Invoke yt_download_worker.py in an isolated subprocess."""
        _ensure_youtube_session_env()
        root = os.path.dirname(os.path.abspath(__file__))
        worker = os.path.join(root, "scripts", "yt_download_worker.py")
        env = os.environ.copy()
        deno_bin = os.path.expanduser("~/.deno/bin")
        venv_bin = os.path.join(root, ".venv", "bin")
        env["PATH"] = f"{deno_bin}:{venv_bin}:" + env.get("PATH", "")

        # Optional: drop proxychains LD_PRELOAD for YouTube (can fix format errors,
        # but breaks YouTube if it only works through the proxy).
        force_direct = os.getenv("YTDLP_CLEAR_PROXYCHAINS", "").strip().lower() in (
            "1", "true", "yes", "on",
        )
        if force_direct:
            env.pop("LD_PRELOAD", None)
            for key in list(env):
                if key.upper().startswith("PROXYCHAINS"):
                    env.pop(key, None)

        def _run_once(run_env, *, auth_modes=None):
            last_err = ""
            modes = auth_modes or self._youtube_subprocess_attempts()
            for auth in modes:
                # Probes never sleep-retry — speed first.
                retry_delays = () if probe else (
                    _BROWSER_RETRY_DELAYS if auth == "browser" else ()
                )
                max_attempts = 1 + len(retry_delays)
                for attempt in range(max_attempts):
                    cmd = [
                        sys.executable,
                        worker,
                        "--url", url,
                        "--outtmpl", output_template or os.path.join(
                            root, "downloads", "_probe.%(ext)s"
                        ),
                        "--quality", str(quality),
                        "--auth", auth,
                    ]
                    if probe:
                        cmd.append("--probe")
                    timeout = self._probe_worker_timeout(auth) if probe else 600
                    if cancel_check and cancel_check():
                        return False, "cancelled"
                    if not _lock_or_cancel(None if probe else cancel_check):
                        return False, "cancelled"
                    try:
                        code, stdout, stderr, cancelled = _run_interruptible(
                            cmd,
                            env=run_env,
                            cwd=root,
                            timeout=timeout,
                            cancel_check=None if probe else cancel_check,
                            user_id=user_id,
                        )
                    except subprocess.TimeoutExpired:
                        last_err = f"timeout after {timeout}s (auth={auth})"
                        logger.warning("YouTube worker %s", last_err)
                        if probe:
                            return False, last_err
                        break
                    finally:
                        _YTDLP_LOCK.release()
                    if cancelled:
                        return False, "cancelled"
                    for line in (stdout or "").splitlines():
                        if line.startswith("yt_worker ") or line == "PROBE_OK":
                            logger.info("%s", line)
                    if code == 0:
                        return True, f"subprocess OK (auth={auth})"
                    err = (stderr or stdout or "").strip() or (
                        f"worker exited {code}"
                    )
                    last_err = err or last_err
                    if cancel_check and cancel_check():
                        return False, "cancelled"
                    # Network/SSL: stop immediately — more auth modes won't help.
                    if probe and _is_network_probe_error(last_err):
                        return False, last_err
                    if auth == "none" and not _anonymous_failure_may_need_cookies(last_err):
                        return False, last_err
                    if auth == "browser" and _is_bot_check_error(last_err):
                        if _cookies_look_authenticated(self.cookies_path):
                            logger.info(
                                "YouTube browser bot_check — switching to cookies.txt"
                            )
                            break
                        if (
                            attempt + 1 < max_attempts
                            and not probe
                        ):
                            delay = retry_delays[attempt]
                            logger.info(
                                "YouTube browser auth bot_check — retry %d/%d after %ds",
                                attempt + 2,
                                max_attempts,
                                delay,
                            )
                            deadline = time.monotonic() + delay
                            while time.monotonic() < deadline:
                                if cancel_check and cancel_check():
                                    return False, "cancelled"
                                time.sleep(
                                    min(0.2, max(0.0, deadline - time.monotonic()))
                                )
                            continue
                    break
            return False, last_err or "YouTube worker failed"

        ok, detail = _run_once(env, auth_modes=auth_modes)
        if ok:
            return True, detail

        if probe and _is_network_probe_error(detail):
            return False, detail

        # If still under proxychains and format/bot_check failed, retry direct once.
        if (
            (_is_format_error(detail) or _is_bot_check_error(detail))
            and not force_direct
            and env.get("LD_PRELOAD")
            and os.getenv("YTDLP_INHERIT_PROXYCHAINS", "").strip().lower()
            not in ("1", "true", "yes", "on")
        ):
            direct_env = env.copy()
            direct_env.pop("LD_PRELOAD", None)
            for key in list(direct_env):
                if key.upper().startswith("PROXYCHAINS"):
                    direct_env.pop(key, None)
            # Probe: one cookieless direct try only — don't re-walk all auth modes.
            direct_modes = ["none"] if probe else auth_modes
            logger.info(
                "YouTube worker failure under proxychains — retrying without LD_PRELOAD"
            )
            ok2, detail2 = _run_once(direct_env, auth_modes=direct_modes)
            if ok2:
                return True, detail2 + " (direct, no proxychains)"
            return False, detail2 or detail
        return False, detail

    def _download_youtube_subprocess(
        self, url, output_template, quality=DEFAULT_QUALITY, cancel_check=None,
        user_id=None,
    ):
        """Download in a fresh worker subprocess, keeping any cookie use out of the bot."""
        logger.info("YouTube subprocess download: %s", url)
        ok, detail = self._run_youtube_worker(
            url, probe=False, output_template=output_template, quality=quality,
            cancel_check=cancel_check, user_id=user_id,
        )
        if not ok and (detail or "").lower() == "cancelled":
            raise RuntimeError("cancelled")
        if not ok and _is_bot_check_error(detail) and self.cookies_from_browser:
            if cancel_check and cancel_check():
                raise RuntimeError("cancelled")
            logger.info(
                "YouTube download bot_check — exporting browser cookies and retrying once"
            )
            refresh_ok, refresh_detail = self.refresh_cookies_from_browser()
            logger.info(
                "Pre-retry cookie refresh: ok=%s detail=%s",
                refresh_ok,
                refresh_detail,
            )
            deadline = time.monotonic() + 3
            while time.monotonic() < deadline:
                if cancel_check and cancel_check():
                    raise RuntimeError("cancelled")
                time.sleep(min(0.2, max(0.0, deadline - time.monotonic())))
            if cancel_check and cancel_check():
                raise RuntimeError("cancelled")
            ok, detail = self._run_youtube_worker(
                url, probe=False, output_template=output_template, quality=quality,
                cancel_check=cancel_check, user_id=user_id,
                auth_modes=[m for m in self._youtube_subprocess_attempts() if m != "none"],
            )
        if ok:
            return True
        raise RuntimeError(detail)

    def _probe_youtube_subprocess(self, thorough=False):
        """Fast health-check via subprocess, in the same order downloads use."""
        urls = []
        if _HEALTH_PROBE_URL:
            urls.append(_HEALTH_PROBE_URL)
        if thorough or os.getenv("YTDLP_PROBE_ALL", "").strip() == "1":
            for url in _probe_urls():
                if url not in urls:
                    urls.append(url)
        last_detail = "subprocess probe failed on all URLs"
        probe_modes = self._probe_auth_attempts()
        for url in urls:
            ok, detail = self._run_youtube_worker(
                url, probe=True, auth_modes=probe_modes,
            )
            if ok:
                vid = url.rsplit("=", 1)[-1]
                return True, f"live probe OK ({detail}; video={vid})"
            last_detail = detail
            if _is_network_probe_error(detail):
                break
        return False, last_detail

    def search_alternatives(self, title, artist, exclude_url=None, limit=6):
        """Other versions of a track, for the user to choose from. Blocking."""
        query = f"{artist or ''} {title or ''}".strip()
        opts = self._build_search_opts()
        by_source = {"YouTube": [], "SoundCloud": []}
        seen = {exclude_url} if exclude_url else set()
        for prefix, count, label in (
            ("ytsearch", limit + 2, "YouTube"), ("scsearch", 4, "SoundCloud"),
        ):
            try:
                with yt_dlp.YoutubeDL(opts) as ydl:
                    info = ydl.extract_info(f"{prefix}{count}:{query}", download=False)
            except Exception as exc:
                logger.warning("Alternative search failed on %s: %s", label, exc)
                continue
            for entry in (info or {}).get("entries") or []:
                url = _candidate_url(entry or {}, label)
                # Only links the direct-download path accepts can be offered.
                url = find_direct_media_url(url) if url else None
                if not url or url in seen:
                    continue
                duration = entry.get("duration")
                if duration and duration > _MAX_ALTERNATIVE_SECONDS:
                    continue
                seen.add(url)
                by_source[label].append({
                    "url": url,
                    "title": entry.get("title") or title or "",
                    "uploader": entry.get("uploader") or entry.get("channel") or "",
                    "duration": int(duration) if duration else None,
                    "source": label,
                })
        # Keep room for SoundCloud: a wrong match often means YouTube has no good copy.
        soundcloud = by_source["SoundCloud"][:_ALTERNATIVE_SOUNDCLOUD_SLOTS]
        return (by_source["YouTube"][:limit - len(soundcloud)] + soundcloud)[:limit]

    def _build_search_opts(self):
        """Fast flat search — no sleep, list results only."""
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'remote_components': ['ejs:github'],
            'extract_flat': 'in_playlist',
            'skip_download': True,
            'noplaylist': True,
            'allowed_extractors': YTDLP_ALLOWED_EXTRACTORS,
            'sleep_interval': 0,
            'max_sleep_interval': 0,
            'socket_timeout': 20,
            'retries': 2,
            'http_headers': {
                'User-Agent': (
                    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                    'AppleWebKit/537.36 (KHTML, like Gecko) '
                    'Chrome/131.0.0.0 Safari/537.36'
                ),
            },
            'extractor_args': {
                'youtube': {
                    'player_client': list(_YT_ANON_CLIENTS),
                }
            },
        }
        return self._apply_auth(ydl_opts)

    async def download_song(self, metadata, progress_reporter=None, cancel_check=None,
                          quality=DEFAULT_QUALITY, user_id=None):
        """Download song with multi-candidate search and multi-layer validation.

        Flat YouTube searches score candidates on title + artist + duration/topic
        signals, then a single best URL is downloaded.

        Returns ``(file_path, error_code, failure_trail)``. On success ``error_code`` is ``None``.
        Failure codes: ``no_match``, ``bot_check``, ``timeout``, ``invalid_file``,
        ``cancelled``, ``drm``, ``unknown``.
        """

        MATCH_THRESHOLD = 65.0
        TITLE_THRESHOLD = 70.0
        EARLY_ACCEPT = 80.0
        QUERY_COVERAGE_MIN = 55.0
        RESULTS_PER_QUERY = 8

        def _is_cancelled():
            try:
                if cancel_check and cancel_check():
                    return True
            except Exception:
                pass
            return bool(user_id is not None and jobs.abort_requested(user_id))

        def _classify_error(err):
            if _is_network_probe_error(err):
                text = str(err or "").lower()
                if "timeout" in text or "timed out" in text:
                    return "timeout"
                return "network"
            text = str(err or "").lower()
            if "cancelled" in text:
                return "cancelled"
            if "confirm you're not a bot" in text or "sign in to confirm" in text:
                return "bot_check"
            if "no video formats found" in text:
                return "bot_check"
            if "format is not available" in text or "probe_no_formats" in text:
                return "invalid_file"
            if "drm" in text:
                return "drm"
            if "404" in text or "not found" in text:
                return "not_found"
            if "timed out" in text or "timeout" in text:
                return "timeout"
            return "unknown"

        original_query = (
            (getattr(metadata, "search_query", None) or "")
            or f"{metadata.title or ''} {metadata.artist or ''}".strip()
        )

        def title_similarity(a, b):
            return difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio() * 100

        def clean_title(title, artist=""):
            """Normalize a display title without destroying Artist - Song layouts."""
            if not title:
                return ""
            title = re.sub(r'\s*\([^)]*official[^)]*\)', '', title, flags=re.IGNORECASE)
            title = re.sub(r'\s*\[[^]]*audio[^]]*\]', '', title, flags=re.IGNORECASE)
            title = re.sub(r'\s*\[[^]]*music video[^]]*\]', '', title, flags=re.IGNORECASE)
            title = re.sub(r'\s*\([^)]*lyrics[^)]*\)', '', title, flags=re.IGNORECASE)
            title = re.sub(r'\s*\([^)]*visualizer[^)]*\)', '', title, flags=re.IGNORECASE)
            title = re.sub(r'\s*\([^)]*remaster[^)]*\)', '', title, flags=re.IGNORECASE)
            title = re.sub(r'\s*\([^)]*(?:from|feat\.?|ft\.?)[^)]*\)', '', title, flags=re.IGNORECASE)
            title = re.sub(r'\s*\[[^]]*(?:from|feat\.?|ft\.?)[^]]*\]', '', title, flags=re.IGNORECASE)
            title = re.sub(r'\s*\|.*$', '', title)
            title = re.sub(r'["\'’‘`´ʻʼ“”]', '', title)
            primary = _primary_artist(artist) if artist else ""
            # YouTube style: "Artist - Song" → keep the song side when left looks like artist.
            parts = re.split(r'\s*[-–]\s*', title, maxsplit=1)
            if len(parts) == 2:
                left, right = parts[0].strip(), parts[1].strip()
                left_is_artist = False
                if artist:
                    left_is_artist = (
                        title_similarity(left, artist) >= 55
                        or (primary and title_similarity(left, primary) >= 55)
                        or _artist_presence(artist, left, "") >= 70
                    )
                if left_is_artist or (not artist and right):
                    title = right
                # else keep full string — do not strip after dash
            if artist:
                pattern = r'^\s*' + re.escape(artist) + r'\s*[-–|:]\s*'
                title = re.sub(pattern, '', title, flags=re.IGNORECASE)
                if primary and primary != artist:
                    pattern = r'^\s*' + re.escape(primary) + r'\s*[-–|:]\s*'
                    title = re.sub(pattern, '', title, flags=re.IGNORECASE)
            return title.strip()

        def search_title(title):
            return clean_title(title or "", "")

        def clean_artist(name):
            if not name:
                return ""
            name = re.sub(r'\s*-\s*Topic\s*$', '', name, flags=re.IGNORECASE)
            name = re.sub(r'VEVO\s*$', '', name, flags=re.IGNORECASE)
            return name.strip()

        def query_coverage(video):
            """How well this candidate matches the user's original search text."""
            if not original_query:
                return 100.0
            # Featured names are usually absent from Topic/official titles.
            # Score coverage without them so "(feat. …)" does not fail the
            # catalog gate when title and primary artist already match.
            coverage_query = _coverage_query(
                original_query, metadata.artist or "",
            ) or original_query
            raw = video.get("title") or ""
            uploader = clean_artist(video.get("uploader") or video.get("channel") or "")
            scores = [score_query_coverage(coverage_query, raw, uploader)]
            parts = re.split(r'\s*[-–—]\s*', raw, maxsplit=1)
            if len(parts) == 2:
                left, right = parts[0], parts[1]
                scores.append(score_query_coverage(coverage_query, left, right))
                scores.append(score_query_coverage(coverage_query, right, left))
            scores.append(
                score_query_coverage(
                    coverage_query,
                    clean_title(raw, metadata.artist),
                    uploader,
                )
            )
            return max(scores)

        expected_duration = getattr(metadata, "duration", None)
        try:
            expected_duration = float(expected_duration) if expected_duration else None
        except (TypeError, ValueError):
            expected_duration = None

        version_required = _required_version_tokens(metadata.title or "")
        if not version_required and original_query:
            version_required = _required_version_tokens(original_query)

        catalog_url = (getattr(metadata, "url", None) or "").lower()
        had_catalog = any(
            host in catalog_url
            for host in (
                "spotify.com", "music.apple.com", "deezer.com",
                "shazam.com", "shz.am",
            )
        )
        is_search_guess = getattr(metadata, "type", None) == "search"
        catalog_identified = had_catalog or (
            not is_search_guess
            and bool((metadata.title or "").strip())
            and getattr(metadata, "type", None) not in ("top", "retry")
        )

        def score(video):
            raw_title = video.get('title', '') or ''
            yt_title = clean_title(raw_title, metadata.artist)
            yt_artist = clean_artist(video.get('uploader', '') or video.get('channel', ''))
            expected_title = clean_title(metadata.title, metadata.artist)
            hay = f"{raw_title} {yt_artist}"
            if version_required and not _version_tokens_satisfied(version_required, hay):
                return None

            # Expected song title must appear in the candidate title (not only artist names).
            if expected_title and not _title_tokens_present(expected_title, raw_title):
                return None

            expected_for_noise = metadata.title or original_query or ""
            if not version_required and _has_noise(raw_title, expected_for_noise):
                return None

            seq_title_sim = title_similarity(yt_title, expected_title)
            token_sim = max(
                _token_title_similarity(expected_title, yt_title),
                _token_title_similarity(expected_title, raw_title),
            )
            # Do NOT boost title_sim from the full original_query — that lets
            # "Artist - OtherSong" score 100% when the query lists the artist.
            title_sim = max(seq_title_sim, token_sim)

            primary = _primary_artist(metadata.artist or "")
            uploader_match = _uploader_artist_match(metadata.artist or "", yt_artist)
            presence = _artist_presence(metadata.artist or "", raw_title, yt_artist)
            uploader_raw = (video.get('uploader', '') or video.get('channel', '') or '').lower()
            is_topic = uploader_raw.endswith('topic') or ' - topic' in uploader_raw
            is_vevo = 'vevo' in uploader_raw
            if is_topic or is_vevo:
                artist_sim = max(uploader_match, presence, 85.0)
            elif uploader_match >= 55:
                artist_sim = max(uploader_match, presence)
            else:
                artist_sim = max(uploader_match, min(presence, 50.0))
            # "Artist - Song" on a label channel is the artist, not a remix account.
            title_credit = _title_artist_credit(raw_title, metadata.artist or "")
            if title_credit >= 85.0:
                artist_sim = max(artist_sim, title_credit)

            # Plain-text search fallback: artist is only a guess — don't hard-reject.
            if (
                not is_search_guess
                and (metadata.artist or "").strip()
                and presence < 55.0
                and artist_sim < 55.0
            ):
                return None
            if (
                had_catalog
                and not version_required
                and not is_topic
                and not is_vevo
                and artist_sim < 85.0
            ):
                return None
            # Catalog links: reject remix accounts that only credit artist in the title.
            if (
                had_catalog
                and not version_required
                and not is_topic
                and not is_vevo
                and uploader_match < 45
                and presence >= 70
            ):
                return None

            combined = (title_sim * 0.7) + (artist_sim * 0.3)

            coverage = query_coverage(video)
            if coverage < QUERY_COVERAGE_MIN:
                return None
            coverage_gate = 75.0
            if version_required:
                coverage_gate = 92.0
            if had_catalog:
                coverage_gate = max(coverage_gate, 80.0)

            combined = (combined * 0.75) + (coverage * 0.25)

            if is_topic or is_vevo:
                combined = min(100.0, combined + 8.0)

            cand_dur = video.get('duration')
            try:
                cand_dur = float(cand_dur) if cand_dur is not None else None
            except (TypeError, ValueError):
                cand_dur = None
            if cand_dur is not None:
                if cand_dur < 60 or cand_dur > 720:
                    return None
                if expected_duration and expected_duration > 0:
                    ratio = abs(cand_dur - expected_duration) / expected_duration
                    if ratio <= 0.15:
                        combined = min(100.0, combined + 6.0)
                    elif ratio > 0.35:
                        if had_catalog and ratio > 0.45:
                            return None
                        combined -= 12.0

            return (
                combined, title_sim, artist_sim, token_sim, yt_title, yt_artist,
                primary, is_topic, coverage, coverage_gate,
            )

        q_title = search_title(metadata.title)
        q_artist = re.sub(r'["\'’‘`´ʻʼ“”]', '', (metadata.artist or "")).strip()
        q_primary = _primary_artist(q_artist) or q_artist

        # Prefer Topic / official audio first for catalog tracks — higher chance
        # of the real song before lyric-channel noise floods early-accept.
        yt_search_strategies = []
        if q_title and q_primary:
            yt_search_strategies.append(f'{q_title} {q_primary} - Topic')
            yt_search_strategies.append(f'{q_title} {q_primary} official audio')
        if original_query:
            yt_search_strategies.append(original_query)
            yt_search_strategies.append(f'{original_query} audio')
        if q_title and q_artist:
            yt_search_strategies.append(f'"{q_title}" "{q_artist}" audio')
            yt_search_strategies.append(f'{q_title} {q_artist}')
        seen_q = set()
        yt_search_strategies = [
            s for s in yt_search_strategies
            if s and not (s in seen_q or seen_q.add(s))
        ][:6]

        sc_search_strategies = []
        if original_query:
            sc_search_strategies.append(original_query)
        sc_search_strategies.append(
            f'{q_title} {q_primary}' if q_primary else f'{q_title} {q_artist}'
        )
        # Avoid bare title-only search when an artist is known — it floods
        # unrelated same-name tracks (e.g. "Echo" → Vortex Records).
        if not q_primary and not q_artist and q_title:
            sc_search_strategies.append(q_title)
        sc_search_strategies = [s for s in sc_search_strategies if s and s.strip()]
        seen_sc = set()
        sc_search_strategies = [
            s for s in sc_search_strategies
            if s and not (s in seen_sc or seen_sc.add(s))
        ]

        output_template = os.path.join(self.download_dir, f"{metadata.id}.%(ext)s")
        search_opts = self._build_search_opts()

        expected_title_clean = clean_title(metadata.title, metadata.artist)
        loop = asyncio.get_event_loop()
        download_pct = {"value": 0.0}

        async def _report(pct, detail):
            if not progress_reporter:
                return
            if getattr(progress_reporter, "progress_mode", "tracks") != "percent":
                return
            try:
                await progress_reporter.update(pct, detail)
            except Exception:
                pass

        if quality not in QUALITIES:
            quality = DEFAULT_QUALITY

        source_url = getattr(metadata, "source_url", None)
        if source_url:
            direct_trail = []
            if _is_cancelled():
                return None, "cancelled", direct_trail
            await _report(
                25,
                msg.progress_detail(metadata.title, metadata.artist, "progress_downloading"),
            )
            direct_pct = {"value": 0.0}

            def _direct_hook(d):
                try:
                    if d.get("status") == "downloading":
                        total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
                        done = d.get("downloaded_bytes") or 0
                        if total:
                            direct_pct["value"] = min(done / float(total), 0.99)
                        else:
                            direct_pct["value"] = min(direct_pct["value"] + 0.02, 0.85)
                    elif d.get("status") == "finished":
                        direct_pct["value"] = 1.0
                except Exception:
                    pass

            ydl_opts = self._build_ydl_opts(
                output_template, progress_hooks=[_direct_hook], quality=quality,
            )
            try:
                def _do_direct():
                    if find_youtube_url(source_url):
                        return self._download_youtube_subprocess(
                            source_url, output_template, quality,
                            cancel_check=_is_cancelled, user_id=user_id,
                        )
                    _ensure_youtube_session_env()
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        return ydl.download([source_url])

                _direct_result, direct_cancelled = await _await_interruptible(
                    loop, _do_direct, _is_cancelled,
                )
                if direct_cancelled or _is_cancelled():
                    return None, "cancelled", direct_trail
            except Exception as e:
                logger.error("Direct URL download failed: %s", e, exc_info=True)
                code = _classify_error(e)
                direct_trail.append({"source": "direct", "error": code})
                return None, code, direct_trail

            file_path = os.path.join(self.download_dir, f"{metadata.id}.mp3")
            if not os.path.exists(file_path):
                prefix = f"{metadata.id}."
                for name in os.listdir(self.download_dir):
                    if name.startswith(prefix) and not name.endswith(".part"):
                        file_path = os.path.join(self.download_dir, name)
                        break
            if not os.path.exists(file_path):
                direct_trail.append({"source": "direct", "error": "invalid_file"})
                return None, "invalid_file", direct_trail

            try:
                audio_file = MutagenMP3(file_path)
                duration = audio_file.info.length
                if duration < 30 or duration > 900:
                    logger.warning("Direct download unusual duration (%.1fs)", duration)
            except Exception:
                pass

            file_size = os.path.getsize(file_path)
            if file_size < 200_000:
                os.remove(file_path)
                direct_trail.append({"source": "direct", "error": "invalid_file"})
                return None, "invalid_file", direct_trail

            await _report(
                82, msg.progress_detail(metadata.title, metadata.artist, "progress_tagging"),
            )
            self._apply_metadata(file_path, metadata)
            return file_path, None, direct_trail

        MAX_CANDIDATES_PER_SOURCE = 5
        failure_trail = []

        async def gather_best(search_prefix, source_label, strategies, pct_start=20, pct_end=40):
            ranked = []
            seen_ids = set()
            bot_blocked = False
            saw_results = False
            saw_error = False
            n = max(len(strategies), 1)

            def _extract_search(q):
                _ensure_youtube_session_env()
                with yt_dlp.YoutubeDL(search_opts) as ydl:
                    return ydl.extract_info(
                        f"{search_prefix}{RESULTS_PER_QUERY}:{q}", download=False
                    )

            for strategy_idx, search_query in enumerate(strategies):
                if _is_cancelled():
                    return [], False, True, saw_results, saw_error
                pct = pct_start + int((pct_end - pct_start) * (strategy_idx / n))
                await _report(
                    pct,
                    msg.progress_detail(
                        metadata.title, metadata.artist, "progress_searching_n",
                        current=strategy_idx + 1, total=n,
                    ),
                )
                try:
                    logger.info(
                        f"[{source_label}] Search attempt {strategy_idx + 1}/{len(strategies)}: {search_query}"
                    )
                    info, search_cancelled = await _await_interruptible(
                        loop,
                        lambda q=search_query: _extract_search(q),
                        _is_cancelled,
                    )
                    if search_cancelled or _is_cancelled():
                        return [], False, True, saw_results, saw_error
                    entries = info.get('entries') if info else None
                    if not entries:
                        logger.warning(f"[{source_label}] Strategy {strategy_idx + 1} returned no results")
                        continue
                    saw_results = True

                    for video in entries:
                        if not video:
                            continue
                        vid = video.get('id')
                        if not vid or vid in seen_ids:
                            continue
                        if not _candidate_url(video, source_label):
                            continue
                        seen_ids.add(vid)

                        scored = score(video)
                        if scored is None:
                            continue
                        (
                            combined, title_sim, artist_sim, token_sim,
                            c_title, c_artist, primary, is_topic, coverage,
                            coverage_gate,
                        ) = scored
                        logger.info(
                            f"[{source_label}] Candidate: Title {title_sim:.1f}%, Artist {artist_sim:.1f}%, "
                            f"Coverage {coverage:.1f}%, Combined {combined:.1f}% | "
                            f"'{c_title}' by '{c_artist}' | "
                            f"Expected: '{expected_title_clean}' by '{metadata.artist}'"
                        )
                        coverage_fail = coverage < coverage_gate
                        title_fail = title_sim < TITLE_THRESHOLD
                        if coverage_fail and (had_catalog or title_fail):
                            topic_ok = (
                                not had_catalog
                                and is_topic
                                and token_sim >= 85.0
                                and artist_sim >= 80.0
                                and (
                                    not version_required
                                    or _version_tokens_satisfied(
                                        version_required, f"{c_title} {c_artist} {video.get('title', '')}"
                                    )
                                )
                            )
                            if not topic_ok:
                                continue
                        ranked.append((combined, video))

                    ranked.sort(key=lambda x: x[0], reverse=True)
                    ranked = ranked[:MAX_CANDIDATES_PER_SOURCE]
                    best_score = ranked[0][0] if ranked else 0

                    if best_score >= EARLY_ACCEPT:
                        logger.info(
                            f"[{source_label}] Early accept at {best_score:.1f}% "
                            f"(strategy {strategy_idx + 1})"
                        )
                        break
                    if strategy_idx >= 1 and best_score >= MATCH_THRESHOLD:
                        logger.info(
                            f"[{source_label}] Stopping early — best {best_score:.1f}% "
                            f"after strategy {strategy_idx + 1}"
                        )
                        break
                except Exception as e:
                    err = str(e)
                    if "confirm you're not a bot" in err or "Sign in to confirm" in err:
                        bot_blocked = True
                        logger.error(
                            f"[{source_label}] Strategy {strategy_idx + 1} blocked by YouTube bot check. "
                            "Refresh logged-in cookies (cookies.txt) or set YTDLP_COOKIES_FROM_BROWSER=chrome"
                        )
                        if source_label == "YouTube":
                            break
                    else:
                        saw_error = True
                        logger.error(f"[{source_label}] Strategy {strategy_idx + 1} failed: {e}")
                    continue
            ranked.sort(key=lambda x: x[0], reverse=True)
            ranked = ranked[:MAX_CANDIDATES_PER_SOURCE]
            if bot_blocked and source_label == "YouTube" and not ranked:
                logger.error(
                    "YouTube bot-check blocked all strategies — falling through to SoundCloud. "
                    "Fix cookies to restore YouTube downloads."
                )
            return ranked, bot_blocked, False, saw_results, saw_error

        if _is_cancelled():
            return None, "cancelled", failure_trail

        _SOURCES = {
            "YouTube": ("ytsearch", yt_search_strategies, msg.t("progress_searching")),
            "SoundCloud": ("scsearch", sc_search_strategies, msg.t("progress_searching")),
        }
        found_by_source = {}
        saw_bot_check = False
        saw_raw_results = False
        saw_search_error = False

        async def search_source(label, pct_start, pct_end):
            """Search one source at most once per download; returns (candidates, cancelled)."""
            nonlocal saw_bot_check, saw_raw_results, saw_search_error
            if label in found_by_source:
                return found_by_source[label], False
            prefix, strategies, note = _SOURCES[label]
            await _report(
                max(pct_start - 2, 0),
                f"{metadata.title} — {metadata.artist}\n{note}",
            )
            ranked, blocked, cancelled, saw_results, saw_error = await gather_best(
                prefix, label, strategies, pct_start, pct_end
            )
            found_by_source[label] = ranked
            saw_bot_check = saw_bot_check or blocked
            saw_raw_results = saw_raw_results or saw_results
            saw_search_error = saw_search_error or saw_error
            return ranked, cancelled

        # When the probe says YouTube is refusing us, downloads would hit the same
        # wall, so try SoundCloud first instead of burning every search strategy on it.
        yt_usable, auth_cancelled = await _await_interruptible(
            loop, self.youtube_auth_ok, _is_cancelled,
        )
        if auth_cancelled or _is_cancelled():
            return None, "cancelled", failure_trail
        yt_usable = bool(yt_usable)
        source_order = ("YouTube", "SoundCloud") if yt_usable else ("SoundCloud", "YouTube")
        if not yt_usable:
            logger.warning(
                "YouTube probe failed — searching SoundCloud first "
                "(YouTube search still runs for ranking; downloads skipped if probe fails)"
            )

        best = None
        for position, label in enumerate(source_order):
            pct_start, pct_end = (20, 38) if position == 0 else (40, 48)
            ranked, cancelled = await search_source(label, pct_start, pct_end)
            if cancelled or _is_cancelled():
                return None, "cancelled", failure_trail
            if ranked and (best is None or ranked[0][0] > best[0]):
                best = ranked[0]
            if position + 1 < len(source_order):
                source_best = ranked[0][0] if ranked else 0.0
                if source_best >= MATCH_THRESHOLD:
                    logger.info(
                        f"Found {label} match ({source_best:.1f}%) — "
                        f"also searching {source_order[position + 1]}"
                    )
                else:
                    best_txt = f"{best[0]:.1f}%" if best else "n/a"
                    logger.warning(
                        f"No valid {label} match (best eligible: {best_txt}) — "
                        f"trying {source_order[position + 1]} fallback"
                    )

        download_queue = []
        for label in ("YouTube", "SoundCloud"):
            for cand in found_by_source.get(label) or []:
                if cand[0] >= MATCH_THRESHOLD:
                    download_queue.append(cand)

        if not download_queue:
            score_txt = f"{best[0]:.1f}%" if best else "n/a"
            logger.error(
                f"No candidate passed validation on any source (title >= {TITLE_THRESHOLD:.0f}% and "
                f"combined >= {MATCH_THRESHOLD:.0f}%). Best eligible: {score_txt}"
            )
            return None, _no_candidate_code(
                nothing_scored=best is None,
                catalog_identified=catalog_identified,
                saw_raw_results=saw_raw_results,
                saw_search_error=saw_search_error,
                saw_bot_check=saw_bot_check,
            ), failure_trail

        def _source_label_for(video):
            extractor = (video.get("extractor") or "").lower()
            url = video.get("url") or video.get("webpage_url") or ""
            if "soundcloud" in extractor or "soundcloud" in url:
                return "SoundCloud"
            return "YouTube"

        yt_items = [c for c in download_queue if _source_label_for(c[1]) == "YouTube"]
        other_items = [c for c in download_queue if _source_label_for(c[1]) != "YouTube"]

        def _clean(cand):
            raw = (cand[1].get("title") or "")
            exp = metadata.title or original_query or ""
            return version_required or not _has_noise(raw, exp)

        yt_clean = [c for c in yt_items if _clean(c)]
        sc_clean = [c for c in other_items if _clean(c)]

        # Prefer official YouTube over SoundCloud flips/remixes; when probe is bad
        # still try YouTube downloads before fan edits.
        if yt_usable:
            download_queue = (yt_clean or yt_items)[:3] + (sc_clean or other_items)[:3]
        else:
            logger.warning(
                "YouTube probe unhealthy — trying YouTube downloads before SoundCloud "
                "(%d yt / %d sc clean candidates)",
                len(yt_clean or yt_items),
                len(sc_clean or other_items),
            )
            download_queue = (yt_clean or yt_items)[:4] + (sc_clean or other_items)[:2]
            if not download_queue:
                return None, "bot_check", failure_trail

        def _yt_hook(d):
            if _is_cancelled():
                raise RuntimeError("cancelled")
            try:
                if d.get("status") == "downloading":
                    total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
                    done = d.get("downloaded_bytes") or 0
                    if total:
                        download_pct["value"] = max(
                            download_pct["value"],
                            min(done / float(total), 0.99),
                        )
                    else:
                        download_pct["value"] = min(download_pct["value"] + 0.02, 0.85)
                elif d.get("status") == "finished":
                    download_pct["value"] = 1.0
            except Exception:
                pass

        async def _download_candidate(candidate):
            score, video = candidate
            source_label = _source_label_for(video)
            url = _candidate_url(video, source_label)
            if not url:
                logger.error(f"Best {source_label} match has no downloadable URL")
                return None, None, "no_match"
            if _is_cancelled():
                return None, None, "cancelled"
            logger.info(
                f"Best {source_label} match {score:.1f}% — '{video.get('title', '')}' "
                f"— downloading {url}"
            )

            need_hydrate = not (
                (video.get("title") or "").strip()
                and _video_thumbnail_url(video)
            )
            if need_hydrate:
                await _report(50, msg.progress_detail(
                    metadata.title, metadata.artist, "progress_preparing_link",
                ))
                video = await self._hydrate_video_info(
                    url, video, loop, cancel_check=_is_cancelled,
                )
            else:
                await _report(50, msg.progress_detail(
                    metadata.title, metadata.artist, "progress_starting_download",
                ))

            if progress_reporter and getattr(progress_reporter, "progress_mode", "") == "percent":
                progress_reporter.reset_phase(52)

            if _is_cancelled():
                return None, None, "cancelled"

            download_pct["value"] = 0.0
            pulse = {"n": 0}

            async def _heartbeat():
                base = 52
                detail = msg.progress_detail(
                    metadata.title, metadata.artist, "progress_downloading_audio",
                )
                while True:
                    if source_label == "YouTube":
                        pulse["n"] = min(pulse["n"] + 1, 9)
                        pct = base + pulse["n"]
                    else:
                        frac = download_pct["value"]
                        pct = base + int(frac * 28)  # 52 → 80
                    await _report(pct, detail)
                    await asyncio.sleep(3)

            # Fresh subprocess for YouTube — it owns the auth order and cookie fallback.
            if source_label == "YouTube":
                heartbeat = asyncio.create_task(_heartbeat())
                try:
                    _yt_result, yt_cancelled = await _await_interruptible(
                        loop,
                        lambda: self._download_youtube_subprocess(
                            url, output_template, quality,
                            cancel_check=_is_cancelled,
                            user_id=user_id,
                        ),
                        _is_cancelled,
                    )
                    if yt_cancelled or _is_cancelled():
                        return None, None, "cancelled"
                except Exception as e:
                    code = _classify_error(e)
                    if code != "cancelled":
                        logger.warning(
                            f"Download of {source_label} match failed ({code}): {url} — {e}"
                        )
                    return None, None, code
                finally:
                    heartbeat.cancel()
                    try:
                        await heartbeat
                    except asyncio.CancelledError:
                        pass

                if _is_cancelled():
                    return None, None, "cancelled"

                path = os.path.join(self.download_dir, f"{metadata.id}.mp3")
                if not os.path.exists(path):
                    prefix = f"{metadata.id}."
                    for name in os.listdir(self.download_dir):
                        if name.startswith(prefix) and not name.endswith(".part"):
                            path = os.path.join(self.download_dir, name)
                            break
                if not os.path.exists(path):
                    logger.warning(
                        f"{source_label} download completed but output file not found"
                    )
                    return None, None, "invalid_file"
                return path, video, None

            ydl_opts = self._build_ydl_opts(
                output_template,
                progress_hooks=[_yt_hook],
                quality=quality,
            )
            heartbeat = asyncio.create_task(_heartbeat())
            try:
                def _do_sc():
                    _ensure_youtube_session_env()
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        return ydl.download([url])

                _sc_result, sc_cancelled = await _await_interruptible(
                    loop, _do_sc, _is_cancelled,
                )
                if sc_cancelled or _is_cancelled():
                    return None, None, "cancelled"
            except Exception as e:
                code = _classify_error(e)
                if code != "cancelled":
                    logger.warning(
                        f"Download of {source_label} match failed ({code}): {url} — {e}"
                    )
                return None, None, code
            finally:
                heartbeat.cancel()
                try:
                    await heartbeat
                except asyncio.CancelledError:
                    pass

            if _is_cancelled():
                return None, None, "cancelled"
            path = os.path.join(self.download_dir, f"{metadata.id}.mp3")
            if not os.path.exists(path):
                logger.warning(f"{source_label} download completed but output file not found")
                return None, None, "invalid_file"
            return path, video, None

        if _is_cancelled():
            return None, "cancelled", failure_trail

        global _ACTIVE_DOWNLOADS
        _ACTIVE_DOWNLOADS += 1
        try:
            file_path = None
            best_video = None
            best_score = 0.0
            last_err = None
            for candidate in download_queue:
                if _is_cancelled():
                    return None, "cancelled", failure_trail
                score, _video = candidate
                file_path, best_video, dl_err = await _download_candidate(candidate)
                if dl_err == "cancelled" or _is_cancelled():
                    return None, "cancelled", failure_trail
                if file_path:
                    best_score = score
                    metadata.matched_source_url = _candidate_url(best_video or _video)
                    break
                last_err = dl_err
                src = _source_label_for(_video)
                failure_trail.append({
                    "source": src,
                    "score": score,
                    "error": dl_err,
                    "title": (_video.get("title") or "")[:120],
                })
                logger.warning(
                    f"{src} candidate failed ({dl_err}, score {score:.1f}%) — trying next"
                )
                # Cool down after YouTube bot-check — burst requests get blocked.
                if dl_err == "bot_check" and src == "YouTube":
                    await asyncio.sleep(5)

            if _is_cancelled():
                return None, "cancelled", failure_trail

            if not file_path:
                return None, last_err or ("bot_check" if saw_bot_check else "no_match"), failure_trail

            try:
                audio_file = MutagenMP3(file_path)
                duration = audio_file.info.length
                if duration < 60 or duration > 600:
                    logger.warning(f"Invalid duration ({duration:.1f}s) - likely wrong track")
                    os.remove(file_path)
                    return None, "invalid_file", failure_trail
                if duration < 90 or duration > 420:
                    logger.warning(f"Unusual duration ({duration:.1f}s) - proceeding anyway")
            except Exception as e:
                logger.warning(f"Duration validation skipped (error: {e})")

            file_size = os.path.getsize(file_path)
            if file_size < 1_000_000:
                logger.warning(f"File too small ({file_size/1024:.0f}KB) - likely wrong track")
                os.remove(file_path)
                return None, "invalid_file", failure_trail

            logger.info(f"Download successful (match {best_score:.1f}%)")
            await _report(82, msg.progress_detail(
                metadata.title, metadata.artist, "progress_tagging",
            ))
            self._enrich_metadata_from_source(metadata, best_video)
            self._apply_metadata(file_path, metadata)
            return file_path, None, failure_trail
        finally:
            _ACTIVE_DOWNLOADS = max(0, _ACTIVE_DOWNLOADS - 1)

    async def _hydrate_video_info(self, download_url, flat_video, loop, cancel_check=None):
        """Replace flat-search stub with full metadata (title, uploader, thumbnail)."""
        opts = {
            "quiet": True,
            "no_warnings": True,
            "skip_download": True,
            "noplaylist": True,
            "socket_timeout": 20,
            "retries": 2,
            "remote_components": ["ejs:github"],
            "extractor_args": {"youtube": {"player_client": list(_YT_ANON_CLIENTS)}},
        }
        self._apply_auth(opts)
        try:
            def _extract_full():
                _ensure_youtube_session_env()
                with yt_dlp.YoutubeDL(opts) as ydl:
                    return ydl.extract_info(download_url, download=False)

            full, hydrate_cancelled = await _await_interruptible(
                loop, _extract_full, lambda: bool(cancel_check and cancel_check()),
            )
            if hydrate_cancelled:
                return flat_video
            if full:
                # Preserve flat fields that full extract might omit oddly
                merged = dict(flat_video or {})
                merged.update(full)
                logger.info(
                    f"Hydrated source info: '{merged.get('title')}' "
                    f"uploader='{merged.get('uploader') or merged.get('channel')}'"
                )
                return merged
        except Exception as e:
            logger.warning(f"Could not hydrate video info: {e}")
        return flat_video

    def file_has_cover(self, file_path):
        try:
            audio = MutagenMP3(file_path, ID3=ID3)
            if not audio.tags:
                return False
            return bool(audio.tags.getall("APIC"))
        except Exception:
            return False

    def file_has_watermark(self, file_path):
        """True when APIC uses the unified cover + logo layout."""
        try:
            audio = MutagenMP3(file_path, ID3=ID3)
            if not audio.tags or not audio.tags.getall("APIC"):
                return False
            for frame in audio.tags.getall("TXXX"):
                if getattr(frame, "desc", "") == "HIIT_WATERMARK_STYLE":
                    style = ""
                    try:
                        if getattr(frame, "text", None):
                            style = str(frame.text[0]).lower()
                    except Exception:
                        style = str(frame).lower()
                    return style == "rounded"
            return False
        except Exception:
            return False

    def telegram_thumbnail_jpeg(self, file_path, max_px=320):
        """JPEG bytes suitable for Telegram sendAudio thumbnail (≤320px)."""
        data = self.extract_cover(file_path)
        if not data:
            return None
        try:
            img = Image.open(io.BytesIO(data))
            if img.mode != "RGB":
                img = img.convert("RGB")
            img.thumbnail((max_px, max_px), Image.Resampling.LANCZOS)
            out = io.BytesIO()
            img.save(out, format="JPEG", quality=85)
            return out.getvalue()
        except Exception:
            return None

    def extract_cover(self, file_path):
        """Return watermarked JPEG cover bytes from an MP3's APIC frame, or None."""
        try:
            audio = MutagenMP3(file_path, ID3=ID3)
            if not audio.tags:
                return None
            apics = audio.tags.getall("APIC")
            if not apics:
                return None
            data = getattr(apics[0], "data", None)
            return bytes(data) if data else None
        except Exception:
            return None

    def file_is_source_enriched(self, file_path):
        """True when tags were written from the downloaded YouTube/SoundCloud title."""
        try:
            audio = MutagenMP3(file_path, ID3=ID3)
            if not audio.tags:
                return False
            for frame in audio.tags.getall("TXXX"):
                if getattr(frame, "desc", "") == "HIIT_SOURCE_ENRICHED":
                    return str(frame).strip() in {"1", "True", "true"}
            return False
        except Exception:
            return False

    def sync_metadata_from_file(self, file_path, metadata):
        """Copy ID3 title/artist into the metadata object used for Telegram send."""
        try:
            audio = MutagenMP3(file_path, ID3=ID3)
            if not audio.tags:
                return
            titles = audio.tags.getall("TIT2")
            artists = audio.tags.getall("TPE1")
            albums = audio.tags.getall("TALB")
            if titles and str(titles[0]):
                metadata.title = str(titles[0])
            if artists and str(artists[0]):
                metadata.artist = str(artists[0])
            if albums and str(albums[0]):
                metadata.album = str(albums[0])
            logger.info(
                f"Synced send metadata from file: '{metadata.title}' by '{metadata.artist}'"
            )
        except Exception as e:
            logger.debug(f"sync_metadata_from_file skipped: {e}")

    def rewatermark_from_file(self, file_path, default_style="rounded"):
        """Re-embed APIC with a freshly-drawn logo stroke (25% bottom-right).

        IMPORTANT: we only repaint the logo region on the already-processed
        artwork. This avoids re-cropping which would look wrong.
        """
        if not file_path or not os.path.exists(file_path):
            return False
        try:
            audio = MutagenMP3(file_path, ID3=ID3)
            if not audio.tags:
                return False

            apics = audio.tags.getall("APIC")
            if not apics:
                return False
            original_artwork = getattr(apics[0], "data", None)
            if not original_artwork:
                return False

            if self._logo_base is None:
                return False
            logo = self._make_dynamic_logo()
            if not logo or logo.width <= 0 or logo.height <= 0:
                return False

            img = Image.open(io.BytesIO(original_artwork))
            if img.mode != "RGBA":
                img = img.convert("RGBA")

            w, h = img.size
            logo_w = max(1, int(w * 0.25))
            base_w, base_h = self._logo_base.size
            logo_h = max(1, int(logo_w * base_h / max(base_w, 1)))

            logo = logo.resize((logo_w, logo_h), Image.Resampling.LANCZOS)
            x = max(0, w - logo_w - COVER_LOGO_MARGIN_RIGHT)
            y = max(0, h - logo_h - COVER_LOGO_MARGIN_BOTTOM)
            img.paste(logo, (x, y), logo)

            out = io.BytesIO()
            img.convert("RGB").save(out, format="JPEG", quality=95)
            processed_artwork = out.getvalue()
            if not processed_artwork:
                return False

            audio.tags.delall("APIC")
            audio.tags.add(
                APIC(
                    encoding=3,
                    mime="image/jpeg",
                    type=3,
                    desc="Cover",
                    data=processed_artwork,
                )
            )
            audio.tags.delall("TXXX:HIIT_WATERMARK_STYLE")
            audio.tags.add(
                TXXX(encoding=3, desc="HIIT_WATERMARK_STYLE", text=["rounded"])
            )
            audio.save(v2_version=3, v1=1)
            return True
        except Exception as e:
            logger.debug(f"rewatermark_from_file failed: {e}")
            return False

    def _enrich_metadata_from_source(self, metadata, video):
        """Upgrade title/artist/artwork from the actual downloaded source.

        For plain-text searches always prefer the source's display name so Telegram
        shows the real track, not the user's raw query split.
        """
        if not video:
            return
        src_title, src_artist = _parse_source_track_name(
            video, expected_artist=metadata.artist or "",
        )
        catalog_url = metadata.url or ""
        had_catalog = bool(getattr(metadata, "url", None)) and any(
            host in catalog_url
            for host in (
                "spotify.com", "music.apple.com", "shazam.com", "shz.am",
                "deezer.com", "deezer.page.link",
            )
        )

        if not had_catalog:
            if src_title:
                metadata.title = src_title
            if src_artist:
                metadata.artist = src_artist
            metadata._source_enriched = True
            logger.info(f"Enriched tags from source: '{metadata.title}' by '{metadata.artist}'")
        else:
            logger.info(
                f"Keeping catalog tags '{metadata.title}' by '{metadata.artist}' "
                f"(source was '{src_title}' by '{src_artist}')"
            )

        # Keep iTunes / Deezer / Spotify / Apple art so the HiiT watermark can
        # be drawn on real album covers. YouTube thumbs are a last resort only.
        thumb = _video_thumbnail_url(video)
        if thumb and not getattr(metadata, "artwork_url", None):
            metadata.artwork_url = thumb
            metadata._artwork_from_youtube = True
            logger.info(f"Using video thumbnail for watermarked cover: {thumb[:80]}")

    def _apply_lyrics(self, audio, lyrics):
        if not lyrics or not lyrics.get("text"):
            return
        audio.tags.delall("USLT")
        audio.tags.delall("SYLT")
        audio.tags.add(USLT(encoding=3, lang="eng", desc="Lyrics", text=lyrics["text"]))
        if lyrics.get("synced"):
            try:
                audio.tags.add(SYLT(
                    encoding=3, lang="eng", format=2, type=1, desc="Synced Lyrics",
                    text=lyrics["synced"],
                ))
            except Exception:
                pass

    def embed_lyrics(self, file_path, lyrics):
        """Embed USLT/SYLT lyrics into an existing MP3 file."""
        if not lyrics or not lyrics.get("text"):
            return
        try:
            audio = MutagenMP3(file_path, ID3=ID3)
            if audio.tags is None:
                audio.add_tags()
            self._apply_lyrics(audio, lyrics)
            audio.save(v2_version=3, v1=1)
            logger.info(f"Lyrics embedded ({lyrics.get('source', 'unknown')})")
        except Exception as e:
            logger.debug(f"Lyrics embed skipped: {e}")

    def _apply_metadata(self, file_path, metadata, lyrics=None):
        try:
            audio = MutagenMP3(file_path, ID3=ID3)
            try:
                audio.add_tags()
            except:
                pass

            if metadata.title:
                audio.tags.add(TIT2(encoding=3, text=metadata.title))
            if metadata.artist:
                audio.tags.add(TPE1(encoding=3, text=metadata.artist))
            if metadata.album:
                audio.tags.add(TALB(encoding=3, text=metadata.album))
            if getattr(metadata, "_source_enriched", False):
                audio.tags.delall("TXXX:HIIT_SOURCE_ENRICHED")
                audio.tags.add(
                    TXXX(encoding=3, desc="HIIT_SOURCE_ENRICHED", text=["1"])
                )
            if lyrics:
                self._apply_lyrics(audio, lyrics)

            if not self._embed_watermarked_cover(audio, metadata):
                logger.info("No artwork embedded for '%s'", metadata.title)

            audio.save(v2_version=3, v1=1)
            logger.info(f"Metadata applied: '{metadata.title}' by '{metadata.artist}'")

        except Exception as e:
            logger.error(f"Metadata error: {e}", exc_info=True)

    def ensure_watermarked_cover(self, file_path, metadata):
        """Embed watermarked APIC on an existing MP3 if missing/outdated."""
        if not file_path or not os.path.exists(file_path):
            return False
        if self.file_has_watermark(file_path):
            return True
        self._apply_metadata(file_path, metadata)
        return self.file_has_watermark(file_path)

    @staticmethod
    def _artwork_headers(url):
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/131.0.0.0 Safari/537.36"
            ),
            "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
        }
        u = (url or "").lower()
        if "ytimg.com" in u or "youtube.com" in u or "ggpht.com" in u:
            headers["Referer"] = "https://www.youtube.com/"
        elif "mzstatic.com" in u or "apple.com" in u:
            headers["Referer"] = "https://music.apple.com/"
        elif "deezer.com" in u or "dzcdn.net" in u:
            headers["Referer"] = "https://www.deezer.com/"
        elif "scdn.co" in u or "spotify.com" in u:
            headers["Referer"] = "https://open.spotify.com/"
        return headers

    def _itunes_artwork_url(self, title, artist):
        query = f"{title or ''} {artist or ''}".strip()
        if len(query) < 3:
            return None
        try:
            response = requests.get(
                "https://itunes.apple.com/search",
                params={"term": query, "media": "music", "entity": "song", "limit": 1},
                timeout=10,
                headers={"User-Agent": "Mozilla/5.0", "Referer": "https://music.apple.com/"},
            )
            results = (response.json() or {}).get("results") or []
            if not results:
                return None
            art = results[0].get("artworkUrl100") or ""
            if not art:
                return None
            from metadata import _normalize_apple_artwork_url
            return _normalize_apple_artwork_url(art)
        except Exception as exc:
            logger.debug("iTunes artwork fallback failed: %s", exc)
            return None

    def _embed_watermarked_cover(self, audio, metadata):
        urls = []
        primary = getattr(metadata, "artwork_url", None)
        if primary:
            from metadata import _normalize_apple_artwork_url
            normalized = _normalize_apple_artwork_url(primary)
            urls.append(normalized)
            if primary != normalized:
                urls.append(primary)
        fallback = self._itunes_artwork_url(metadata.title, metadata.artist)
        if fallback and fallback not in urls:
            urls.append(fallback)
        if not urls:
            return False

        for art_url in urls:
            try:
                response = requests.get(
                    art_url, timeout=15, headers=self._artwork_headers(art_url),
                )
                if response.status_code != 200 or not response.content:
                    logger.warning(
                        "Artwork fetch failed: status=%s url=%s",
                        getattr(response, "status_code", "?"),
                        art_url[:80],
                    )
                    continue
                # Skip wide social banners (cover already inset) — try next URL.
                try:
                    probe = Image.open(io.BytesIO(response.content))
                    pw, ph = probe.size
                    if pw > 0 and ph > 0 and (pw / ph > 1.25 or ph / pw > 1.25):
                        logger.info(
                            "Skipping non-square artwork %sx%s (%s)",
                            pw, ph, art_url[:80],
                        )
                        continue
                except Exception:
                    pass
                processed = self._process_cover_artwork(response.content)
                if not processed:
                    logger.warning("Artwork processing returned None")
                    continue
                audio.tags.delall("APIC")
                audio.tags.delall("TXXX:HIIT_WATERMARK_STYLE")
                audio.tags.add(
                    TXXX(encoding=3, desc="HIIT_WATERMARK_STYLE", text=["rounded"])
                )
                audio.tags.add(APIC(
                    encoding=3,
                    mime="image/jpeg",
                    type=3,
                    desc="Cover",
                    data=processed,
                ))
                logger.info("Embedded cover artwork with HiiT Radio logo")
                return True
            except Exception as exc:
                logger.error("Artwork error for %s: %s", art_url[:80], exc)
        return False

    @staticmethod
    def _cover_corner_radius(min_dim):
        return max(
            COVER_ART_CORNER_RADIUS_MIN_PX,
            int(min_dim * COVER_ART_CORNER_RADIUS_RATIO),
        )

    @staticmethod
    def _round_corners(img, radius):
        """Return RGBA image with soft rounded corners (transparent outside)."""
        img = img.convert("RGBA")
        w, h = img.size
        radius = max(1, min(int(radius), w // 2, h // 2))
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, w, h), radius=radius, fill=255)
        out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        out.paste(img, (0, 0), mask)
        return out

    def _process_cover_artwork(self, original_artwork_bytes):
        """Unified cover pipeline for every source.

        1. Center-crop to square (no distortion)
        2. Subtle rounded corners on the art
        3. White border: pad = 30% of min dimension on each side
        4. Resize bordered canvas to 600x600 (LANCZOS)
        5. Paste hiit-radio.png at 25% width, bottom-right (30px from edges)
           (logo already has a thin white stroke via ``_make_dynamic_logo``)
        6. JPEG quality 95
        """
        try:
            img = Image.open(io.BytesIO(original_artwork_bytes))
            if img.mode != "RGB":
                img = img.convert("RGB")

            w, h = img.size
            min_dim = min(w, h)
            left = (w - min_dim) // 2
            top = (h - min_dim) // 2
            img = img.crop((left, top, left + min_dim, top + min_dim))

            img = self._round_corners(
                img, radius=self._cover_corner_radius(min_dim),
            )

            pad = int(min_dim * 0.3)
            new_size = min_dim + 2 * pad
            bordered = Image.new("RGB", (new_size, new_size), "white")
            bordered.paste(img, (pad, pad), img)

            target_size = 600
            bordered = bordered.resize((target_size, target_size), Image.Resampling.LANCZOS)

            logo = self._make_dynamic_logo()
            if not logo or logo.width <= 0 or logo.height <= 0:
                logger.warning("hiit-radio.png NOT FOUND (dynamic logo unavailable)")
                out = io.BytesIO()
                bordered.save(out, format="JPEG", quality=95)
                return out.getvalue()

            logo_w = int(target_size * 0.25)
            logo_h = int(logo_w * logo.height / logo.width)
            logo = logo.resize((logo_w, logo_h), Image.Resampling.LANCZOS)

            x = max(0, target_size - logo_w - COVER_LOGO_MARGIN_RIGHT)
            y = max(0, target_size - logo_h - COVER_LOGO_MARGIN_BOTTOM)
            bordered.paste(logo, (x, y), logo)

            out = io.BytesIO()
            bordered.save(out, format="JPEG", quality=95)
            logger.debug("Logo added at (%s,%s) on %sx%s", x, y, target_size, target_size)
            return out.getvalue()

        except Exception as e:
            logger.error(f"Cover artwork failed: {e}", exc_info=True)
            try:
                img = Image.open(io.BytesIO(original_artwork_bytes))
                if img.mode != "RGB":
                    img = img.convert("RGB")
                out = io.BytesIO()
                img.save(out, format="JPEG", quality=95)
                return out.getvalue()
            except Exception:
                return None

    # Back-compat aliases used by older call sites / artwork button fallback.
    def _process_apple_music_artwork(self, original_artwork_bytes):
        return self._process_cover_artwork(original_artwork_bytes)

    def _process_itunes_query_artwork(self, original_artwork_bytes):
        return self._process_cover_artwork(original_artwork_bytes)

    async def cleanup(self, file_path):
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception as e:
            logger.error(f"Cleanup error: {e}")