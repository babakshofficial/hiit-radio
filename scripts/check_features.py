#!/usr/bin/env python3
"""Checks for version picking, song recognition, gift links and the weekly mix. No network.

Usage: python scripts/check_features.py
"""

import asyncio
import os
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(1, str(ROOT / "scripts"))
WORK = tempfile.mkdtemp(prefix="hiit_feature_check_")
os.environ.update(
    BOT_TOKEN="123:check",
    ADMIN_ID="1",
    DATABASE_PATH=str(Path(WORK) / "check.db"),
    CACHE_DIR=str(Path(WORK) / "cache"),
    YTDLP_COOKIES=str(Path(WORK) / "cookies.txt"),
    REQUIRED_CHANNEL="",
    LLM_API_KEY="",
)
os.chdir(WORK)

from telegram.error import Forbidden  # noqa: E402

import download_orchestrator  # noqa: E402
import main as bot_main  # noqa: E402
import song_recognition  # noqa: E402
import weekly_mix  # noqa: E402
from database import Database  # noqa: E402
from downloader import MusicDownloader  # noqa: E402
from metadata import AppleMusicMetadata  # noqa: E402
from recommendations import recommendation_keyboard, resolve_track_ref_full  # noqa: E402

USER = "2001"
WEEK = weekly_mix.MIX_INTERVAL_SEC


class FakeBot:
    def __init__(self, error=None):
        self.sent = []
        self.error = error

    async def send_message(self, chat_id, text, reply_markup=None):
        if self.error:
            raise self.error
        self.sent.append(SimpleNamespace(chat_id=chat_id, text=text, keyboard=reply_markup))


def fresh_db():
    db = Database(str(Path(WORK) / f"db_{time.time_ns()}.db"))
    db.touch_user(USER)
    return db


def seed_chart(db, n=8):
    for i in range(n):
        db.log_download("9", f"Song {i}", f"Artist {i}", "youtube", None, None, None, False)


def buttons(markup):
    return [b for row in markup.inline_keyboard for b in row]


def check_wrong_version_button_keeps_delivered_url():
    markup = recommendation_keyboard(
        "Artist", "Song", matched_url="https://www.youtube.com/watch?v=abc",
    )
    alt = [b for b in buttons(markup) if b.callback_data.startswith("alt:list:")]
    assert len(alt) == 1 and len(alt[0].callback_data.encode()) <= 64
    token = alt[0].callback_data.split(":")[2]
    assert resolve_track_ref_full(token)["matched_url"].endswith("v=abc")


def check_alternatives_only_offer_downloadable_links():
    results = {
        "ytsearch": [
            {"id": "delivered", "url": "https://www.youtube.com/watch?v=delivered", "title": "Same"},
            {"id": "good", "url": "https://www.youtube.com/watch?v=good", "title": "Good",
             "uploader": "Up", "duration": 200},
            {"id": "long", "url": "https://www.youtube.com/watch?v=long", "title": "10 hours",
             "duration": 36000},
            {"id": "evil", "url": "http://127.0.0.1/x?youtube.com", "title": "Evil"},
            None,
        ],
        "scsearch": [
            {"id": "1", "webpage_url": "https://soundcloud.com/a/b", "title": "SC"},
            {"id": "2", "url": "https://api.soundcloud.com/tracks/2", "title": "API only"},
        ],
    }

    class FakeYdl:
        def __init__(self, opts):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

        def extract_info(self, query, download=False):
            return {"entries": results[query.split(":")[0].rstrip("0123456789")]}

    import downloader as dl
    real = dl.yt_dlp.YoutubeDL
    dl.yt_dlp.YoutubeDL = FakeYdl
    try:
        found = MusicDownloader(download_dir=str(Path(WORK) / "dl")).search_alternatives(
            "Song", "Artist", "https://www.youtube.com/watch?v=delivered",
        )
    finally:
        dl.yt_dlp.YoutubeDL = real
    assert [f["url"] for f in found] == [
        "https://www.youtube.com/watch?v=good", "https://soundcloud.com/a/b",
    ], found
    assert found[0]["source"] == "YouTube" and found[1]["source"] == "SoundCloud"


def check_chosen_version_stays_out_of_shared_cache():
    class FakeCache:
        puts = 0

        def get(self, *a):
            raise AssertionError("a chosen version must not read the shared cache")

        def put(self, *a):
            type(self).puts += 1

    db = fresh_db()
    orchestrator = download_orchestrator.DownloadOrchestrator.__new__(
        download_orchestrator.DownloadOrchestrator,
    )
    target = Path(WORK) / "picked.mp3"
    target.write_bytes(b"x")

    class FakeDownloader:
        async def download_song(self, metadata, **kwargs):
            return str(target), None, []

    orchestrator.db = db
    orchestrator.cache = FakeCache()
    orchestrator.music_downloader = FakeDownloader()

    async def no_lyrics(*a):
        return None

    orchestrator._embed_lyrics = no_lyrics
    meta = bot_main._track_from_names("Song", "Artist")
    meta.source_url = meta.url = "https://www.youtube.com/watch?v=good"
    meta.is_replacement = True
    meta.search_query = "song artist"
    path, _platform, cached, code = asyncio.run(orchestrator.get_or_download(meta, quality="192"))
    assert path == str(target) and code is None and not cached
    assert FakeCache.puts == 0


def check_only_first_replacement_is_free():
    denied, started = [], []

    async def fake_deny(message, bot, user):
        denied.append(True)
        return True

    async def not_busy(message, context):
        return False

    real = (bot_main._deny_quota, bot_main._reject_if_busy, bot_main._start_job, bot_main._spawn_job)
    bot_main._deny_quota = fake_deny
    bot_main._reject_if_busy = not_busy
    bot_main._start_job = lambda context, kind: {}
    bot_main._spawn_job = lambda context, job, coro: (started.append(True), coro.close())
    try:
        context = SimpleNamespace(bot=None)
        meta = bot_main._track_from_names("Song", "Artist")
        meta.alt_entry = {"free": True}
        asyncio.run(bot_main._download_and_send(None, None, meta, context))
        assert started and not denied, "over-quota users can still fix a wrong match"
        started.clear()
        meta.alt_entry = {"free": False}
        asyncio.run(bot_main._download_and_send(None, None, meta, context))
        assert denied and not started, "later swaps use normal quota"
    finally:
        (bot_main._deny_quota, bot_main._reject_if_busy,
         bot_main._start_job, bot_main._spawn_job) = real


def check_quota_flag():
    manager = bot_main.user_manager
    manager.record_download(USER, "Song", "Artist", "youtube", count_quota=False)
    now = time.time()
    assert manager.db.count_rate_events_between(USER, now - 60, now + 60) == 0
    manager.record_download(USER, "Song", "Artist", "youtube")
    assert manager.db.count_rate_events_between(USER, now - 60, now + 60) == 1


def check_recognition_parsing_and_limit():
    parse = song_recognition.parse_result
    assert parse({"track": {"title": "T", "subtitle": "A"}}) == {"title": "T", "artist": "A"}
    assert parse({"matches": []}) is None and parse(None) is None
    assert parse({"track": {"title": "  "}}) is None
    for i in range(song_recognition.RATE_LIMIT):
        assert song_recognition.within_rate_limit("u", now=100.0 + i)
    assert not song_recognition.within_rate_limit("u", now=200.0)
    assert song_recognition.within_rate_limit("u", now=5000.0), "the limit resets"


def check_recognition_handles_junk_and_missing_library():
    junk = Path(WORK) / "junk.bin"
    junk.write_bytes(b"not media")

    async def run():
        return await song_recognition._extract_clip(str(junk), str(Path(WORK) / "out.wav"))

    assert asyncio.run(run()) is False

    path = os.environ["PATH"]
    os.environ["PATH"] = str(Path(WORK) / "empty")
    try:
        asyncio.run(run())
    except song_recognition.RecognitionUnavailable:
        pass
    else:
        raise AssertionError("a missing ffmpeg must report recognition as unavailable")
    finally:
        os.environ["PATH"] = path


def check_mix_is_opt_in():
    db = fresh_db()
    seed_chart(db)
    bot = FakeBot()
    now = time.time()
    assert db.list_weekly_mix_due(now, WEEK) == []
    assert asyncio.run(weekly_mix.send_mix(bot, db, USER, now=now)) is False
    assert not bot.sent


def _no_catalog():
    async def search(query):
        return None
    AppleMusicMetadata.search_by_query = staticmethod(search)


def check_mix_sends_at_most_weekly():
    _no_catalog()
    db = fresh_db()
    seed_chart(db)
    db.set_weekly_mix(USER, True)
    bot = FakeBot()
    now = time.time()
    assert asyncio.run(weekly_mix.send_mix(bot, db, USER, now=now)) is True
    assert asyncio.run(weekly_mix.send_mix(bot, db, USER, now=now + 60)) is False
    db.set_weekly_mix(USER, False)
    db.set_weekly_mix(USER, True)
    assert asyncio.run(weekly_mix.send_mix(bot, db, USER, now=now + 120)) is False
    assert len(bot.sent) == 1, "toggling must not produce extra mixes"
    assert db.list_weekly_mix_due(now + 60, WEEK) == []
    assert db.list_weekly_mix_due(now + WEEK + 1, WEEK) == [USER]

    sent = bot.sent[0]
    picks = [b for b in buttons(sent.keyboard) if b.callback_data.startswith("mixpick:")]
    assert picks and len(picks) <= weekly_mix.MIX_SIZE
    assert any(b.callback_data == "mix:off" for b in buttons(sent.keyboard))
    item_id = int(picks[0].callback_data.split(":")[1])
    assert db.get_weekly_mix_item(item_id, USER), "picks must survive a restart"
    assert db.get_weekly_mix_item(item_id, "other") is None, "picks belong to their user"


def check_mix_skips_what_user_heard_and_blocks():
    _no_catalog()
    db = fresh_db()
    seed_chart(db)
    db.log_download(USER, "Song 0", "Artist 0", "youtube", None, None, None, False)
    db.set_weekly_mix(USER, True)
    bot = FakeBot()
    asyncio.run(weekly_mix.send_mix(bot, db, USER))
    assert "Song 0" not in bot.sent[0].text
    assert bot.sent[0].text.count("Song ") == weekly_mix.MIX_SIZE

    db = fresh_db()
    seed_chart(db)
    db.set_weekly_mix(USER, True)
    asyncio.run(weekly_mix.send_mix(FakeBot(Forbidden("blocked")), db, USER))
    assert not db.get_weekly_mix_enabled(USER), "stop messaging someone who blocked the bot"


def check_mix_retries_after_send_failure():
    _no_catalog()
    db = fresh_db()
    seed_chart(db)
    db.set_weekly_mix(USER, True)
    now = time.time()
    assert asyncio.run(weekly_mix.send_mix(FakeBot(RuntimeError("down")), db, USER, now=now)) is False
    assert db.list_weekly_mix_due(now, WEEK) == [USER]


def check_mix_ai_picks():
    db = fresh_db()
    seed_chart(db)
    db.log_download(USER, "Heard", "Me", "youtube", None, None, None, False)
    db.set_weekly_mix(USER, True)

    async def catalog(query):
        if "Fake" in query:
            return None
        title, artist = query.rsplit(" ", 1)
        return SimpleNamespace(title=title, artist=artist)

    async def good(history, user_id=None, limit=10):
        recs = [
            {"title": "Real", "artist": "One"},
            {"title": "Fake", "artist": "Two"},
            {"title": "Heard", "artist": "Me"},
        ]
        return recs, {"model": "m", "success": True, "recommendations_count": 3}

    async def bad(history, user_id=None, limit=10):
        raise RuntimeError("LLM down")

    real = (weekly_mix.recommend_songs, weekly_mix.llm_configured, AppleMusicMetadata.search_by_query)
    weekly_mix.llm_configured = lambda: True
    AppleMusicMetadata.search_by_query = staticmethod(catalog)
    try:
        weekly_mix.recommend_songs = good
        picks, _ = asyncio.run(weekly_mix.build_mix(db, USER))
        titles = [p["title"] for p in picks]
        assert titles[0] == "Real", titles
        assert "Fake" not in titles, "songs missing from the catalog are dropped"
        assert "Heard" not in titles, "songs the user already downloaded are dropped"
        assert len(picks) == weekly_mix.MIX_SIZE, "charts fill the remaining places"

        weekly_mix.recommend_songs = bad
        picks, _ = asyncio.run(weekly_mix.build_mix(db, USER))
        assert len(picks) == weekly_mix.MIX_SIZE, "an AI outage still produces a mix"
    finally:
        weekly_mix.recommend_songs, weekly_mix.llm_configured = real[:2]
        AppleMusicMetadata.search_by_query = staticmethod(real[2])


def check_mix_release_window():
    db = fresh_db()
    db.follow_artist(USER, "New Artist", "77")
    today = time.strftime("%Y-%m-%d", time.gmtime())
    db.mark_release_notified("77", "fresh", "Fresh Album", today)
    db.mark_release_notified("77", "stale", "Old Album", "2001-01-01")
    db.mark_release_notified("88", "unfollowed", "Other", today)
    assert [r["title"] for r in db.recent_releases_for_user(USER)] == ["Fresh Album"]


DAY = 86400


def _related_catalog(n=12):
    """Stub Deezer: every seed artist has the same pool of related tracks."""
    calls = []

    async def related(artist, per_artist=3, related_limit=5):
        calls.append(artist)
        return [{"title": f"Related {i}", "artist": f"Other {i % 4}"} for i in range(n)]

    real = weekly_mix.catalog.fetch_related_tracks
    weekly_mix.catalog.fetch_related_tracks = related
    return calls, real


def check_mix_frequency_sets_the_interval():
    db = fresh_db()
    now = time.time()
    db.set_weekly_mix(USER, True)
    assert db.get_mix_frequency(USER) == "weekly", "existing opt-ins stay weekly"
    db.claim_weekly_mix(USER, now)
    assert db.list_weekly_mix_due(now + DAY + 1) == []
    assert db.list_weekly_mix_due(now + WEEK + 1) == [USER]

    db.set_mix_frequency(USER, "daily")
    assert db.list_weekly_mix_due(now + 60) == []
    assert db.list_weekly_mix_due(now + DAY + 1) == [USER]
    assert db.claim_weekly_mix(USER, now + 60) is False, "one daily mix per day"
    assert db.claim_weekly_mix(USER, now + DAY + 1) == now
    try:
        db.set_mix_frequency(USER, "hourly")
        raise AssertionError("unknown frequency accepted")
    except ValueError:
        pass


def check_daily_mix_uses_related_artists_without_repeats():
    _no_catalog()
    db = fresh_db()
    seed_chart(db)
    for i in range(3):
        db.log_download(USER, f"Mine {i}", "Seed Artist", "youtube", None, None, None, False)
    db.set_weekly_mix(USER, True)
    db.set_mix_frequency(USER, "daily")
    calls, real = _related_catalog()
    real_llm = weekly_mix.llm_configured
    weekly_mix.llm_configured = lambda: (_ for _ in ()).throw(AssertionError("daily must not call the LLM"))
    try:
        bot = FakeBot()
        now = time.time()
        assert asyncio.run(weekly_mix.send_mix(bot, db, USER, now=now)) is True
        assert asyncio.run(weekly_mix.send_mix(bot, db, USER, now=now + 3600)) is False
        assert asyncio.run(weekly_mix.send_mix(bot, db, USER, now=now + DAY + 1)) is True
        assert "Seed Artist" in calls
        day1, day2 = ({line for line in m.text.splitlines()[1:] if line} for m in bot.sent)
        assert all("Related" in line for line in day1 | day2), "picks come from related artists"
        assert len(day1) == len(day2) == weekly_mix.MIX_SIZE
        assert not day1 & day2, "a daily pick is not repeated the next day"
        labels = [b.callback_data for b in buttons(bot.sent[0].keyboard)]
        assert "mix:weekly" in labels and "mix:off" in labels
        assert any(c.startswith("mixfb:") and c.endswith(":-1") for c in labels)
    finally:
        weekly_mix.catalog.fetch_related_tracks = real
        weekly_mix.llm_configured = real_llm


def check_mix_feedback_shapes_later_picks():
    _no_catalog()
    db = fresh_db()
    seed_chart(db)
    ids = db.save_weekly_mix_items(USER, [
        {"title": "Song 0", "artist": "Artist 0"},
        {"title": "Song 1", "artist": "Artist 1"},
        {"title": "Extra", "artist": "Artist 1"},
    ], now=time.time() - 40 * DAY)  # Old enough to be outside the no-repeat window.
    assert db.set_mix_feedback("other", ids[0], -1) is None, "only the owner can rate"
    assert db.set_mix_feedback(USER, ids[0], -1)
    db.set_mix_feedback(USER, ids[1], -1)
    db.set_mix_feedback(USER, ids[2], 1)
    db.set_mix_feedback(USER, ids[2], -1)  # Changing a rating replaces it.
    summary = db.mix_feedback_summary(USER)
    assert summary["disliked_artists"] == {"artist 1"}
    assert not summary["liked"]

    picks, _ = asyncio.run(weekly_mix.build_mix(db, USER))
    titles = {p["title"] for p in picks}
    artists = {p["artist"] for p in picks}
    assert "Song 0" not in titles, "a disliked pick is not suggested again"
    assert "Artist 1" not in artists, "an artist disliked twice is left out"
    assert len(picks) == weekly_mix.MIX_SIZE


def check_mix_respects_send_hours():
    db = fresh_db()
    # 2026-01-01 00:00 UTC is 03:30 in Tehran; 12:00 UTC is 15:30.
    assert weekly_mix._within_send_hours(1767225600) is False
    assert weekly_mix._within_send_hours(1767225600 + 12 * 3600) is True
    real = weekly_mix._within_send_hours
    weekly_mix._within_send_hours = lambda now=None: False
    try:
        db.set_weekly_mix(USER, True)
        seed_chart(db)
        bot = FakeBot()
        assert asyncio.run(weekly_mix.run_due(bot, db)) == 0 and not bot.sent
    finally:
        weekly_mix._within_send_hours = real


class FakeMessage:
    def __init__(self, text=None, **media):
        self.text = text
        self.chat_id = int(USER)
        self.replies = []
        self.voice = media.get("voice")
        self.video_note = media.get("video_note")
        self.video = media.get("video")
        self.audio = media.get("audio")

    async def reply_text(self, text, reply_markup=None, **kwargs):
        reply = SimpleNamespace(text=text, keyboard=reply_markup, edits=[])

        async def edit_text(new_text, reply_markup=None, **kw):
            reply.text, reply.keyboard = new_text, reply_markup

        reply.edit_text = edit_text
        self.replies.append(reply)
        return reply


def _context(**extra):
    bot = FakeBot()
    bot.username = "HiitCheckBot"
    tasks = []

    def create_task(coro):
        tasks.append(coro)

    return SimpleNamespace(
        bot=bot, args=[], user_data={},
        application=SimpleNamespace(create_task=create_task), tasks=tasks, **extra,
    )


def _user(uid=USER):
    return SimpleNamespace(
        id=int(uid), username=None, first_name="X", last_name=None,
        language_code="en", is_bot=False, full_name="X",
    )


def _press(data, context, uid=USER):
    message = FakeMessage()
    edits = []

    async def answer(*a, **k):
        return None

    async def edit_message_text(text, **k):
        edits.append(text)

    query = SimpleNamespace(
        data=data, message=message, from_user=_user(uid), answer=answer,
        edit_message_text=edit_message_text,
    )
    update = SimpleNamespace(
        callback_query=query, effective_user=_user(uid), effective_message=message,
        effective_chat=SimpleNamespace(id=int(uid)), message=None,
    )
    asyncio.run(bot_main.callback_handler(update, context))
    return message, edits


def check_buttons_route_to_their_features():
    db = bot_main.user_manager.database
    seed_chart(db)
    _no_catalog()

    # Weekly mix on and off.
    context = _context()
    message, _ = _press("mix:on", context)
    assert db.get_weekly_mix_enabled(USER) and message.replies
    assert context.tasks, "turning it on sends the first mix"
    context.tasks[0].close()
    _press("mix:off", context)
    assert not db.get_weekly_mix_enabled(USER)

    # Daily and weekly switches, and feedback that belongs to its owner.
    context = _context()
    _press("mix:daily", context)
    assert db.get_weekly_mix_enabled(USER) and db.get_mix_frequency(USER) == "daily"
    for task in context.tasks:
        task.close()
    _press("mix:weekly", context)
    assert db.get_mix_frequency(USER) == "weekly"
    for task in context.tasks:
        task.close()
    item = db.save_weekly_mix_items(USER, [{"title": "Rated", "artist": "R"}])[0]
    _press(f"mixfb:{item}:-1", _context(), uid="2002")
    assert ("Rated", "R") not in db.mix_feedback_summary(USER)["disliked"]
    message, _ = _press(f"mixfb:{item}:-1", _context())
    assert ("Rated", "R") in db.mix_feedback_summary(USER)["disliked"]
    assert not message.replies, "rating answers with a toast, not a message"
    _press("mixfb:junk", _context())

    # Gift menu.
    message, _ = _press("pay:gift", _context())
    labels = [b.callback_data for b in buttons(message.replies[0].keyboard)]
    assert "pay:gift_weekly" in labels and "pay:gift_monthly" in labels

    # A mix pick belongs to its owner.
    item_id = db.save_weekly_mix_items(USER, [{"title": "Song", "artist": "A"}])[0]
    downloads = []

    async def fake_named(message, user, context, title, artist):
        downloads.append((title, artist))

    real = bot_main._download_named_track
    bot_main._download_named_track = fake_named
    try:
        _press(f"mixpick:{item_id}", _context())
        assert downloads == [("Song", "A")]
        downloads.clear()
        message, _ = _press(f"mixpick:{item_id}", _context(), uid="2002")
        assert not downloads and message.replies, "another user's pick must not download"

        # A recognized song.
        token = bot_main.remember_track_ref("Found", "Singer")
        _press(f"recog:{token}", _context())
        assert downloads == [("Found", "Singer")]
    finally:
        bot_main._download_named_track = real


def check_only_admin_can_refund():
    db = bot_main.user_manager.database
    db.touch_user(USER)
    row, _, _ = bot_main.payments.apply_purchase(
        db, USER, bot_main.payments.KIND_WEEKLY, 75, "XTR", "route_charge",
    )
    calls = []

    async def refund(user_id, telegram_payment_charge_id):
        calls.append(telegram_payment_charge_id)

    context = _context()
    context.bot.refund_star_payment = refund
    _press(f"refund:confirm:{row['id']}", context, uid=USER)
    assert not calls and db.get_payment(row["id"])["status"] == "paid", "non-admin refund"

    update = SimpleNamespace(
        effective_user=_user(USER), message=FakeMessage(), effective_message=None,
    )
    context.args = [str(row["id"])]
    asyncio.run(bot_main.refund_command(update, context))
    asyncio.run(bot_main.payments_command(update, context))
    assert not update.message.replies, "admin commands must stay silent for others"

    _, edits = _press(f"refund:confirm:{row['id']}", context, uid="1")
    assert calls == ["route_charge"] and edits
    assert db.get_payment(row["id"])["status"] == "refunded"


def check_alternative_buttons():
    token = bot_main.remember_track_ref(
        "Song", "Artist", matched_url="https://www.youtube.com/watch?v=old",
    )
    items = [{
        "url": "https://www.youtube.com/watch?v=new", "title": "Song live",
        "uploader": "Up", "duration": 200, "source": "YouTube",
    }]
    real_search = bot_main.downloader.search_alternatives
    real_send = bot_main._download_and_send
    sent = []

    async def fake_send(message, user, metadata, context):
        sent.append(metadata)

    bot_main.downloader.search_alternatives = lambda *a: items
    bot_main._download_and_send = fake_send
    try:
        context = _context()
        message, _ = _press(f"alt:list:{token}", context)
        keyboard = message.replies[0].keyboard
        pick = [b for b in buttons(keyboard) if b.callback_data.startswith("alt:pick:")]
        assert len(pick) == 1 and len(pick[0].callback_data.encode()) <= 64
        _press(pick[0].callback_data, context)
        chosen = sent[0]
        assert chosen.source_url == items[0]["url"] and chosen.is_replacement
        assert (chosen.title, chosen.artist) == ("Song", "Artist")
        assert chosen.alt_entry["free"] is True

        message, _ = _press(f"alt:pick:{token}:9", context)
        assert len(sent) == 1 and message.replies, "an out-of-range pick is rejected"
        message, _ = _press("alt:pick:deadbeef:0", _context())
        assert len(sent) == 1 and message.replies, "a pick from before a restart expires"
    finally:
        bot_main.downloader.search_alternatives = real_search
        bot_main._download_and_send = real_send


def _media_update(**media):
    message = FakeMessage(**media)
    return SimpleNamespace(
        message=message, effective_message=message, effective_user=_user("2003"),
        effective_chat=SimpleNamespace(id=2003),
    ), message


def check_voice_note_flow():
    class Media:
        file_size = 1000

        async def get_file(self):
            async def download_to_drive(path):
                Path(path).write_bytes(b"x")
            return SimpleNamespace(download_to_drive=download_to_drive)

    real = song_recognition.recognize_file

    async def found(path):
        assert os.path.exists(path)
        return {"title": "Faded", "artist": "Alan Walker"}

    async def nothing(path):
        return None

    async def broken(path):
        raise song_recognition.RecognitionUnavailable("down")

    try:
        song_recognition.recognize_file = found
        update, message = _media_update(voice=Media())
        asyncio.run(bot_main.recognize_media_handler(update, _context()))
        reply = message.replies[0]
        assert "Faded" in reply.text
        assert buttons(reply.keyboard)[0].callback_data.startswith("recog:")

        song_recognition.recognize_file = nothing
        update, message = _media_update(video_note=Media())
        asyncio.run(bot_main.recognize_media_handler(update, _context()))
        assert not buttons(message.replies[0].keyboard)[0].callback_data.startswith("recog:")

        song_recognition.recognize_file = broken
        update, message = _media_update(video=Media())
        asyncio.run(bot_main.recognize_media_handler(update, _context()))
        assert message.replies, "a recognizer outage must get an answer, not an exception"

        big = Media()
        big.file_size = song_recognition.MAX_FILE_BYTES + 1
        song_recognition.recognize_file = found
        update, message = _media_update(video=big)
        asyncio.run(bot_main.recognize_media_handler(update, _context()))
        assert len(message.replies) == 1 and "Faded" not in message.replies[0].text

        # A pending prompt owns the next message.
        update, message = _media_update(voice=Media())
        context = _context()
        bot_main.set_await_input(context, "search")
        asyncio.run(bot_main.recognize_media_handler(update, context))
        assert not message.replies
    finally:
        song_recognition.recognize_file = real


def check_gift_link_via_start():
    db = bot_main.user_manager.database
    _, _, result = bot_main.payments.apply_purchase(
        db, "3001", bot_main.payments.KIND_GIFT_WEEKLY, 75, "XTR", "start_charge",
    )
    message = FakeMessage(text="/start")
    update = SimpleNamespace(
        message=message, effective_message=message, effective_user=_user("3002"),
        effective_chat=SimpleNamespace(id=3002),
    )
    context = _context()
    context.args = [f"gift_{result['code']}"]

    async def no_sync(*a, **k):
        return None

    real = bot_main._sync_commands_lang
    bot_main._sync_commands_lang = no_sync
    try:
        asyncio.run(bot_main.start(update, context))
    finally:
        bot_main._sync_commands_lang = real
    assert message.replies and "✅" in message.replies[0].text
    assert bot_main.entitlements.resolve_tier(db, "3002")[0] == "premium"


def check_paysupport_needs_no_channel_and_reaches_admin():
    captured = {}
    real_create, real_submit = (
        bot_main.error_report.create_context, bot_main.error_report.submit_and_notify,
    )

    def fake_create(db, user, **kw):
        captured.update(kw)
        return 1

    async def fake_submit(bot, db, rid, user):
        return "ok", None

    bot_main.error_report.create_context = fake_create
    bot_main.error_report.submit_and_notify = fake_submit
    try:
        message = FakeMessage(text="/paysupport")
        update = SimpleNamespace(
            message=message, effective_message=message, effective_user=_user("3003"),
            effective_chat=SimpleNamespace(id=3003),
        )
        context = _context()
        asyncio.run(bot_main.paysupport_command(update, context))
        assert bot_main.peek_await_input(context)["kind"] == "paysupport"

        message.text = "I paid and got nothing"
        asyncio.run(bot_main.consume_await_input(update, context))
        assert captured["kind"] == "payment"
        assert captured["user_message"] == "I paid and got nothing"
        assert len(message.replies) == 2
    finally:
        bot_main.error_report.create_context = real_create
        bot_main.error_report.submit_and_notify = real_submit


def _fake_deezer_browse(path, **params):
    if path == "/genre":
        return {"data": [{"id": 0, "name": "All"}, {"id": 132, "name": "Pop"},
                         {"id": 95, "name": "Kids"}, {"id": 106, "name": "Electro"}]}
    if path == "/chart/132/tracks":
        return {"data": [
            {"id": 1, "title": "Pop One", "artist": {"name": "Singer"}, "duration": 200},
            {"id": 2, "title": "Pop Two", "artist": {"name": "Band"}, "duration": 180},
        ]}
    raise bot_main.catalog.CatalogError("down")


def check_genre_browse_flow():
    import browse
    browse._cache.clear()
    real = browse.catalog._deezer_get
    browse.catalog._deezer_get = _fake_deezer_browse
    sent, collections = [], []

    async def fake_send(message, user, meta, context, *a, **k):
        sent.append(meta)

    async def fake_process(update, context, tracks, name, *a, **k):
        collections.append((name, [t.title for t in tracks]))

    real_send, real_process = bot_main._download_and_send, bot_main.process_playlist
    bot_main._download_and_send, bot_main.process_playlist = fake_send, fake_process
    try:
        context = _context()
        _, edits = _press("brw:list", context)
        assert edits, "genre list edits in place"
        text, markup = asyncio.run(browse.genres_view(lambda: []))
        assert [b.callback_data for b in buttons(markup)] == ["brw:g:132", "brw:g:106"], \
            "All and Kids are hidden"

        _, edits = _press("brw:g:132", context)
        assert "Pop One — Singer" in edits[0] and "Pop Two — Band" in edits[0]
        _press("brw:t:2", context)
        assert [m.title for m in sent] == ["Pop Two"]
        sent[0].title = "changed by the download flow"
        assert browse.picked_track(context, "2").title == "Pop Two", "shared chart is not mutated"

        _press("brw:all:132", context)
        assert collections and collections[0][1] == ["Pop One", "Pop Two"]

        # A failing chart shows a message instead of an empty list.
        _, edits = _press("brw:g:106", context)
        assert "Electro" in edits[0]
        message, _ = _press("brw:t:9", context)
        assert message.replies, "a stale pick says so"
    finally:
        browse.catalog._deezer_get = real
        bot_main._download_and_send, bot_main.process_playlist = real_send, real_process
        browse._cache.clear()


def check_genre_list_falls_back_when_deezer_is_down():
    import browse
    browse._cache.clear()
    real = browse.catalog._deezer_get

    def down(path, **params):
        raise bot_main.catalog.CatalogError("down")

    browse.catalog._deezer_get = down
    try:
        assert asyncio.run(browse.genres()) == browse.FALLBACK_GENRES
    finally:
        browse.catalog._deezer_get = real
        browse._cache.clear()


def check_new_releases_feed():
    import new_releases
    db = fresh_db()
    now = time.time()
    today = time.strftime("%Y-%m-%d", time.gmtime(now))
    old = time.strftime("%Y-%m-%d", time.gmtime(now - 40 * 86400))
    db.follow_artist(USER, "Followed One", "111")
    for _ in range(3):
        db.log_download("9", "Hit", "Chart Star & Guest", "youtube", None, None, None, False)
    db.log_download("9", "X", "Nobody Known", "youtube", None, None, None, False)

    searches = []

    async def fake_deezer(path, **params):
        searches.append(params.get("q"))
        if params.get("q") == "Chart Star":
            return {"data": [{"id": 222, "name": "chart star"}]}
        return {"data": [{"id": 999, "name": "Somebody Else"}]}

    albums = {
        "111": [
            {"id": 1, "title": "Fresh", "release_date": today, "record_type": "single",
             "link": "https://www.deezer.com/album/1"},
            {"id": 2, "title": "Old", "release_date": old, "record_type": "album"},
        ],
        "222": [{"id": 3, "title": "Star EP", "release_date": today, "record_type": "ep"}],
    }

    async def fake_albums(artist_id, limit=5):
        return albums.get(str(artist_id), [])

    real = (new_releases._deezer, new_releases.catalog.fetch_artist_latest_albums, new_releases._CALL_GAP)
    new_releases._deezer = fake_deezer
    new_releases.catalog.fetch_artist_latest_albums = fake_albums
    new_releases._CALL_GAP = 0
    new_releases._artist_ids.clear()
    new_releases._state.update(last_refresh=None, running=False)
    try:
        assert new_releases.is_stale()
        assert asyncio.run(new_releases.refresh(db, now=now)) == 2
    finally:
        new_releases._deezer, new_releases.catalog.fetch_artist_latest_albums, new_releases._CALL_GAP = real
    assert "Chart Star" in searches, "chart artists are looked up by their primary name"
    assert not new_releases.is_stale()

    text, markup = new_releases.feed_view(db, lambda: [])
    assert "Fresh — Followed One" in text and "Star EP — Chart Star" in text
    assert "Old" not in text and "Nobody" not in text, "old albums and unmatched artists stay out"
    links = [b.callback_data for b in buttons(markup)]
    assert "newrel:https://www.deezer.com/album/1" in links
    assert "newrel:https://www.deezer.com/album/3" in links, "missing link falls back to the album URL"

    assert new_releases.primary_artist("A feat. B") == "A"
    assert new_releases.primary_artist("Memories (feat. Kid Cudi)") == "Memories"
    assert new_releases.primary_artist("David Guetta & Bebe Rexha") == "David Guetta"


def check_new_command_refreshes_in_background_when_stale():
    import new_releases
    new_releases._state.update(last_refresh=None, running=False)
    message = FakeMessage(text="/new")
    update = SimpleNamespace(
        message=message, effective_message=message, effective_user=_user(),
        effective_chat=SimpleNamespace(id=int(USER)),
    )
    context = _context()
    asyncio.run(bot_main.new_releases_command(update, context))
    assert len(context.tasks) == 1, "a stale feed starts one background refresh"
    context.tasks[0].close()
    assert message.replies, "the command answers right away"


def check_track_social_proof_caption():
    import social_proof
    from cache_manager import content_key
    db = fresh_db()
    # Nothing yet: first download of a track shows no line.
    assert social_proof.track_caption(db, "Song", "Band") is None
    db.log_download("1", "Song", "Band", "youtube", None, None, None, False)
    db.log_download("2", " song ", "BAND", "youtube", None, None, None, False)
    db.log_download("3", "Other", "Band", "youtube", None, None, None, False)
    for uid in ("1", "2"):
        db.touch_user(uid)
        db.add_favorite(uid, "Song", "Band", content_key=content_key("Song", "Band", ""))
    # Two earlier downloads (case/space-insensitive) + the one being sent.
    assert social_proof.track_caption(db, "Song", "Band") == "❤️ 2 · ⬇️ 3"
    assert social_proof.track_caption(db, "Other", "Band") == "⬇️ 2"

    class Broken:
        def track_social_counts(self, *a):
            raise RuntimeError("db down")

    assert social_proof.track_caption(Broken(), "Song", "Band") is None, "never blocks delivery"
    assert bot_main.msg.compact_count(1234) == "1.2k"
    assert bot_main.msg.compact_count(999_950) == "1M"


def check_sent_track_carries_social_caption():
    db = bot_main.user_manager.database
    for uid in ("5001", "5002"):
        db.log_download(uid, "Caption Song", "Caption Band", "youtube", None, None, None, False)
    sent = {}

    class Msg:
        async def reply_audio(self, audio, **kw):
            sent.update(kw)

    meta = SimpleNamespace(title="Caption Song", artist="Caption Band")
    asyncio.run(bot_main._send_track_audio(Msg(), meta, "file-id", "youtube_cache_id"))
    assert sent["caption"] == "⬇️ 3", sent


def _log_at(db, ts, title, artist, n=1):
    for _ in range(n):
        db.log_download("9", title, artist, "youtube", None, None, None, False)
    with db._conn() as conn:
        conn.execute(
            "UPDATE download_history SET created_at=? WHERE created_at > ?",
            (ts, ts + 60),
        )


def check_chart_movement_new_and_history():
    import charts
    db = fresh_db()
    now = time.time()
    day = 86400
    # Three non-overlapping 7-day windows, oldest first.
    _log_at(db, now - 17 * day, "A", "X", 5)   # two weeks back: A #1, E #2
    _log_at(db, now - 17 * day, "E", "V", 2)
    _log_at(db, now - 10 * day, "A", "X", 5)   # last week: A, B, C
    _log_at(db, now - 10 * day, "B", "Y", 3)
    _log_at(db, now - 10 * day, "C", "Z", 1)
    _log_at(db, now - 2 * day, "B", "Y", 6)    # this week: B, A, D, E, C
    _log_at(db, now - 2 * day, "A", "X", 4)
    _log_at(db, now - 2 * day, "D", "W", 3)
    _log_at(db, now - 2 * day, "E", "V", 2)
    _log_at(db, now - 2 * day, "C", "Z", 1)

    rows = {r["title"]: r for r in charts.get_chart(db, "songs", "week", now=now)}
    got = {t: (r["rank"], r["movement"], r["delta"], r["peak"], r["weeks"]) for t, r in rows.items()}
    assert got == {
        "B": (1, "up", 1, 1, 2),
        "A": (2, "down", 1, 1, 3),
        "D": (3, "new", 0, 3, 1),
        "E": (4, "back", 0, 2, 2),
        "C": (5, "down", 2, 3, 2),
    }, got
    marks = {t: charts.movement_mark(r) for t, r in rows.items()}
    assert marks == {"B": "▲1", "A": "▼1", "D": "🆕", "E": "🔁", "C": "▼2"}, marks

    artists = {r["artist"]: r for r in charts.get_chart(db, "artists", "week", now=now)}
    assert artists["Y"]["rank"] == 1 and artists["Y"]["movement"] == "up"

    # The 24h chart compares with the day before; all-time has no movement.
    assert all(r["weeks"] is None for r in charts.get_chart(db, "songs", "day", now=now))
    assert all(r["movement"] is None for r in charts.get_chart(db, "songs", "all", now=now))


def check_top_toggles_and_artist_rows():
    db = bot_main.user_manager.database
    seed_chart(db)
    context = _context()
    message, edits = _press("top:artists:week", context)
    assert edits, "the toggle edits the chart in place"
    assert context.user_data["top_artist_cache"], "artist rows are remembered"
    first = context.user_data["top_artist_cache"]["1"]
    opened = {}

    async def fake_open(message, name, ctx, user_id):
        opened["name"] = name

    real = bot_main._open_artist_by_name
    bot_main._open_artist_by_name = fake_open
    try:
        _press("topart:1", context)
    finally:
        bot_main._open_artist_by_name = real
    assert opened["name"] == first

    _press("top:songs:all", context)
    assert context.user_data["top_cache"], "song rows keep their download buttons"


def _init_playlists():
    import user_playlists
    user_playlists.init(
        user_manager=bot_main.user_manager,
        download_tracks=bot_main._download_playlist_items,
        back_row=bot_main._back_row,
    )


def _playlist_press(data, context, uid=USER):
    _init_playlists()
    message, edits = _press(data, context, uid)
    texts = [r.text for r in message.replies] + edits
    return message, texts


def check_playlist_crud_and_order():
    import user_playlists
    from recommendations import remember_track_ref
    db = bot_main.user_manager.database
    uid = "4001"
    db.touch_user(uid)
    context = _context()

    # New playlist from a track card: name prompt, then the track lands in it.
    token = remember_track_ref("Song A", "Artist A", album="Album A")
    _playlist_press(f"upl:add:{token}", context, uid)
    _playlist_press(f"upl:new:{token}", context, uid)
    pending = bot_main.peek_await_input(context)
    assert pending and pending["kind"] == user_playlists.INPUT_NAME
    message = FakeMessage(text="  Road   trip ")
    update = SimpleNamespace(
        message=message, effective_message=message, effective_user=_user(uid),
        effective_chat=SimpleNamespace(id=int(uid)),
    )
    assert asyncio.run(bot_main.consume_await_input(update, context))
    [pl] = db.list_playlists(uid)
    assert pl["name"] == "Road trip" and pl["track_count"] == 1
    pid = pl["id"]

    for title in ("Song B", "Song C"):
        t = remember_track_ref(title, "Artist B")
        _playlist_press(f"upl:put:{pid}:{t}", context, uid)
    _, texts = _playlist_press(f"upl:put:{pid}:{remember_track_ref('Song B', 'Artist B')}", context, uid)
    assert bot_main.msg.t("upl_track_exists", name="Road trip") in texts, texts
    assert [i["title"] for i in db.list_playlist_items(pid)] == ["Song A", "Song B", "Song C"]

    items = db.list_playlist_items(pid)
    _playlist_press(f"upl:up:{items[2]['id']}:0", context, uid)   # C above B
    _playlist_press(f"upl:dn:{items[0]['id']}:0", context, uid)   # A below C
    assert [i["title"] for i in db.list_playlist_items(pid)] == ["Song C", "Song A", "Song B"]
    _playlist_press(f"upl:rm:{items[1]['id']}:0", context, uid)
    assert [i["title"] for i in db.list_playlist_items(pid)] == ["Song C", "Song A"]

    # Someone else can't change or even see a private playlist.
    _playlist_press(f"upl:delok:{pid}", context, "4002")
    _playlist_press(f"upl:rm:{items[0]['id']}:0", context, "4002")
    _, texts = _playlist_press(f"upl:v:{pid}", context, "4002")
    assert db.get_playlist(pid) and len(db.list_playlist_items(pid)) == 2
    assert bot_main.msg.t("upl_not_found") in texts, texts

    # Delete asks first, then removes tracks too.
    _playlist_press(f"upl:del:{pid}", context, uid)
    assert db.get_playlist(pid)
    _playlist_press(f"upl:delok:{pid}", context, uid)
    assert db.get_playlist(pid) is None and db.list_playlist_items(pid) == []


def check_playlist_limits():
    import user_playlists
    db = bot_main.user_manager.database
    uid = "4010"
    db.touch_user(uid)
    _init_playlists()
    for i in range(user_playlists.FREE_MAX_PLAYLISTS):
        playlist, err = user_playlists._create(uid, f"P{i}")
        assert playlist and not err
    playlist, err = user_playlists._create(uid, "one too many")
    assert playlist is None and err == "upl_limit_playlists"
    pid = db.list_playlists(uid)[0]["id"]
    for i in range(user_playlists.FREE_MAX_TRACKS):
        assert db.add_playlist_item(pid, f"T{i}", "A", None, f"k{i}", user_playlists.FREE_MAX_TRACKS) == "added"
    assert db.add_playlist_item(pid, "x", "A", None, "kx", user_playlists.FREE_MAX_TRACKS) == "full"


def check_playlist_share_link_and_follow():
    import user_playlists
    db = bot_main.user_manager.database
    owner, friend = "4020", "4021"
    db.touch_user(owner)
    db.touch_user(friend)
    _init_playlists()
    playlist, _ = user_playlists._create(owner, "Shared")
    db.add_playlist_item(playlist["id"], "Song", "Artist", None, "k1", 10)
    context = _context()
    message, _ = _playlist_press(f"upl:sh:{playlist['id']}", context, owner)
    link = message.replies[-1].text.split()[-1]
    assert link.startswith("https://t.me/HiitCheckBot?start=pl_")
    assert db.get_playlist(playlist["id"])["is_public"] == 1, "sharing makes it public"

    payload = link.split("start=", 1)[1]
    assert user_playlists.parse_start_payload([payload]) == playlist["share_token"]
    assert user_playlists.parse_start_payload(["pl_../x"]) is None
    message = FakeMessage(text="/start")
    update = SimpleNamespace(
        message=message, effective_message=message, effective_user=_user(friend),
        effective_chat=SimpleNamespace(id=int(friend)),
    )
    context = _context()
    context.args = [payload]

    async def no_sync(*a, **k):
        return None

    real = bot_main._sync_commands_lang
    bot_main._sync_commands_lang = no_sync
    try:
        asyncio.run(bot_main.start(update, context))
    finally:
        bot_main._sync_commands_lang = real
    assert "Shared" in message.replies[0].text
    follow = [b for row in message.replies[0].keyboard.inline_keyboard for b in row
              if b.callback_data.startswith("upl:fo:")]
    assert follow, "a visitor gets a Follow button"
    _playlist_press(follow[0].callback_data, context, friend)
    assert [p["id"] for p in db.list_followed_playlists(friend)] == [playlist["id"]]

    # Making it private hides it from followers and from the link.
    _playlist_press(f"upl:priv:{playlist['id']}", context, owner)
    assert db.list_followed_playlists(friend) == []
    _, texts = _playlist_press(f"upl:v:{playlist['id']}", context, friend)
    assert bot_main.msg.t("upl_not_found") in texts, texts


def check_playlist_download_all_uses_collection_flow():
    import user_playlists
    db = bot_main.user_manager.database
    uid = "4030"
    db.touch_user(uid)
    _init_playlists()
    playlist, _ = user_playlists._create(uid, "DL")
    db.add_playlist_item(playlist["id"], "One", "Band", "LP", "k1", 10)
    db.add_playlist_item(playlist["id"], "Two", "Band", None, "k2", 10)
    seen = {}

    async def fake_process(update, context, tracks, name, *a, **k):
        seen["name"] = name
        seen["tracks"] = [(t.title, t.artist, t.album) for t in tracks]

    real = bot_main.process_playlist
    bot_main.process_playlist = fake_process
    try:
        _playlist_press(f"upl:dl:{playlist['id']}", _context(), uid)
    finally:
        bot_main.process_playlist = real
    assert seen == {"name": "DL", "tracks": [("One", "Band", "LP"), ("Two", "Band", None)]}


def check_track_card_has_add_to_playlist():
    from recommendations import recommendation_keyboard
    kb = recommendation_keyboard("Artist", "Song")
    assert any(b.callback_data.startswith("upl:add:") for b in buttons(kb))


def check_muted_artist_gets_no_release_alert():
    import release_checker
    db = fresh_db()
    for uid in ("6001", "6002"):
        db.touch_user(uid)
        db.follow_artist(uid, "Loud Band", "777")
    db.set_artist_alerts_muted("6002", "777", True)
    assert [u for u, _ in db.get_followers("777")] == ["6001"]
    db.mark_release_notified("777", "old-1", "Old", "2020-01-01")  # baseline exists
    today = time.strftime("%Y-%m-%d", time.gmtime())

    async def fake_albums(artist_id, limit=5):
        return [{"id": 42, "title": "Brand New", "release_date": today,
                 "artist": {"name": "Loud Band"}}]

    real = release_checker.catalog.fetch_artist_latest_albums
    release_checker.catalog.fetch_artist_latest_albums = fake_albums
    real_sleep = release_checker._BATCH_SLEEP
    release_checker._BATCH_SLEEP = 0
    bot = FakeBot()
    try:
        asyncio.run(release_checker.check_new_releases(bot, db))
    finally:
        release_checker.catalog.fetch_artist_latest_albums = real
        release_checker._BATCH_SLEEP = real_sleep
    assert [m.chat_id for m in bot.sent] == [6001], "muted followers get no alert"
    mute = [b.callback_data for b in buttons(bot.sent[0].keyboard)
            if b.callback_data.startswith("fmute:")]
    assert mute == ["fmute:777"], "every alert offers a mute button"
    assert db.is_following("6002", "777"), "muting keeps the follow"


def check_mute_toggles_from_following_and_alert():
    db = bot_main.user_manager.database
    uid = "6010"
    db.touch_user(uid)
    db.follow_artist(uid, "Quiet Band", "888")
    context = _context()

    # From /following: toggles in place, bell icon flips.
    text, markup = bot_main._following_view(uid)
    assert "fmute:888:list" in [b.callback_data for b in buttons(markup)]
    _, edits = _press("fmute:888:list", context, uid)
    assert edits and "Quiet Band 🔕" in edits[0]
    assert db.get_followers("888") == []
    _press("funmute:888:list", context, uid)
    assert [u for u, _ in db.get_followers("888")] == [uid]

    # From an alert: replies with a confirmation.
    message, _ = _press("fmute:888", context, uid)
    assert message.replies and db.get_followers("888") == []

    # Not following that artist: nothing changes.
    message, _ = _press("fmute:999", context, uid)
    assert message.replies[0].text == bot_main.msg.not_following()


def check_source_tags_never_swap_title_and_artist():
    from downloader import _parse_source_track_name as parse
    video = {"title": "David Guetta - Memories (feat. Kid Cudi)", "uploader": "Party Mix"}
    # The artist we were looking for decides which side is the artist.
    for expected in ("David Guetta", "David Guetta & Kid Cudi"):
        assert parse(video, expected_artist=expected) == ("Memories (feat. Kid Cudi)", "David Guetta")
    assert parse({"title": "Memories - David Guetta", "uploader": "x"}, "David Guetta") == \
        ("Memories", "David Guetta")
    assert parse({"title": "Xavier - Xa", "uploader": "x"}, "Xa") == ("Xavier", "Xa"), \
        "whole words only"
    # Uploader still wins, and with nothing to go on the old default holds.
    assert parse({"title": "David Guetta - Memories", "uploader": "David Guetta"}, "") == \
        ("Memories", "David Guetta")
    assert parse({"title": "Song Name - Some Singer", "uploader": "Random"}, "") == \
        ("Song Name", "Some Singer")

    # Deezer tracks keep their catalog title/artist (the bug behind swapped rows).
    dl = MusicDownloader.__new__(MusicDownloader)
    for url in ("https://www.deezer.com/track/4462523432", "https://deezer.page.link/abc"):
        meta = SimpleNamespace(title="Memories (feat. Kid Cudi)", artist="David Guetta", url=url)
        dl._enrich_metadata_from_source(meta, {"title": "Random Upload - Wrong Name", "uploader": "x"})
        assert (meta.title, meta.artist) == ("Memories (feat. Kid Cudi)", "David Guetta"), url
    # Plain searches are still upgraded from the source, oriented correctly.
    meta = SimpleNamespace(title="memories", artist="David Guetta", url=None)
    dl._enrich_metadata_from_source(meta, video)
    assert (meta.title, meta.artist) == ("Memories (feat. Kid Cudi)", "David Guetta"), vars(meta)


def check_new_commands_and_handlers_are_listed():
    import bot_commands
    public = dict(bot_commands.PUBLIC_COMMANDS)
    admin = dict(bot_commands.ADMIN_COMMANDS)
    for name in ("mix", "gift", "terms", "paysupport", "playlists", "new", "browse"):
        assert name in public and name not in admin
    for name in ("refund", "payments"):
        assert name in admin and name not in public


def main():
    for name, check in sorted(globals().items()):
        if name.startswith("check_"):
            check()
    print("feature checks OK")


if __name__ == "__main__":
    main()
