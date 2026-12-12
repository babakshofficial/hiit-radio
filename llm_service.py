"""LLM-powered song recommendations from download history."""

import json
import logging
import os
import re
import time

import aiohttp

logger = logging.getLogger(__name__)


def _log_url(url: str) -> str:
    """Host + path prefix only — never log API keys embedded in URLs."""
    try:
        from urllib.parse import urlsplit
        parts = urlsplit(url)
        path = (parts.path or "")[:96]
        return f"{parts.scheme}://{parts.netloc}{path}"
    except Exception:
        return "<redacted>"


DISCOVER_CACHE_TTL = 3600
_discover_cache = {}

_OPENROUTER_BASE = "https://openrouter.ai/api/v1"


def _api_key():
    return (
        os.getenv("LLM_API_KEY", "").strip()
        or os.getenv("OPENROUTER_API_KEY", "").strip()
    )


def _api_base():
    raw = (os.getenv("LLM_API_BASE", "") or "").strip()
    if not raw:
        # If only an OpenRouter key is set, default the base URL.
        if os.getenv("OPENROUTER_API_KEY", "").strip() or "openrouter" in (
            os.getenv("LLM_API_KEY", "") or ""
        ).lower():
            return _OPENROUTER_BASE
        return ""
    return raw.rstrip("/")


def is_configured():
    return bool(_api_key() and _api_base())


def _completions_url(api_base):
    """Build .../chat/completions from common OpenAI-compatible base variants."""
    base = (api_base or "").strip().rstrip("/")
    if not base:
        return ""
    if base.endswith("/chat/completions"):
        return base

    lowered = base.lower()
    # Allow paste shortcuts for OpenRouter.
    if lowered in {
        "https://openrouter.ai",
        "http://openrouter.ai",
        "https://openrouter.ai/api",
        "http://openrouter.ai/api",
    }:
        return f"{_OPENROUTER_BASE}/chat/completions"
    if lowered.rstrip("/") == _OPENROUTER_BASE:
        return f"{_OPENROUTER_BASE}/chat/completions"

    return f"{base}/chat/completions"


def _message_text(message):
    """Extract assistant text; some reasoning models put the answer only in reasoning."""
    if not isinstance(message, dict):
        return ""
    content = message.get("content")
    if isinstance(content, str) and content.strip():
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") in ("text", "output_text"):
                parts.append(block.get("text") or "")
            elif isinstance(block, str):
                parts.append(block)
        joined = "\n".join(p for p in parts if p).strip()
        if joined:
            return joined
    reasoning = message.get("reasoning")
    if isinstance(reasoning, str) and reasoning.strip():
        return reasoning
    return ""


def _truthy_env(name):
    return os.getenv(name, "").strip().lower() in {"1", "true", "yes", "on"}


def _normalize_key(title, artist):
    return (
        (title or "").strip().lower(),
        (artist or "").strip().lower(),
    )


def _history_keys(history):
    keys = set()
    for row in history or []:
        if row.get("title"):
            keys.add(_normalize_key(row["title"], row.get("artist")))
    return keys


def _format_history(history):
    lines = []
    for row in history:
        title = (row.get("title") or "").strip()
        if not title:
            continue
        artist = (row.get("artist") or "").strip()
        album = (row.get("album") or "").strip()
        parts = [title]
        if artist:
            parts.append(artist)
        if album:
            parts.append(f"album:{album}")
        lines.append(" - ".join(parts))
    return "\n".join(lines)


def _parse_recommendations(content, limit):
    content = (content or "").strip()
    if not content:
        return []

    data = None
    try:
        data = json.loads(content)
    except json.JSONDecodeError:
        match = re.search(r"\[.*\]", content, re.DOTALL)
        if match:
            try:
                data = json.loads(match.group(0))
            except json.JSONDecodeError:
                pass

    if data is None:
        return []

    if isinstance(data, dict):
        for key in ("recommendations", "songs", "tracks", "items", "results"):
            if isinstance(data.get(key), list):
                data = data[key]
                break
        else:
            return []

    if not isinstance(data, list):
        return []

    recs = []
    for item in data:
        if not isinstance(item, dict):
            continue
        title = (item.get("title") or item.get("track") or item.get("name") or "").strip()
        artist = (item.get("artist") or item.get("performer") or "").strip()
        if title:
            recs.append({"title": title, "artist": artist})
        if len(recs) >= limit:
            break
    return recs


def get_cached_recommendations(user_id):
    entry = _discover_cache.get(str(user_id))
    if not entry:
        return None
    if time.time() - entry["ts"] > DISCOVER_CACHE_TTL:
        _discover_cache.pop(str(user_id), None)
        return None
    return entry["recs"]


def set_cached_recommendations(user_id, recs):
    _discover_cache[str(user_id)] = {"ts": time.time(), "recs": recs}


async def recommend_songs(history, user_id=None, limit=10, avoid=None):
    """Return (list of {title, artist} dicts, usage_meta) or (None, usage_meta) on failure."""
    model = os.getenv("LLM_MODEL", "gpt-4o-mini").strip()
    usage = {
        "model": model,
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_tokens": 0,
        "success": False,
        "recommendations_count": 0,
    }
    if not is_configured():
        return None, usage

    api_base = _api_base()
    api_key = _api_key()
    url = _completions_url(api_base)

    history_text = _format_history(history)
    if not history_text:
        usage["success"] = True
        return [], usage

    system_prompt = (
        "You are a music recommendation assistant. "
        "Given a user's recent download history, suggest new songs they would enjoy. "
        "Do not recommend songs already in their history. "
        "Mix artists they like with similar discoveries. "
        "Respond with ONLY valid JSON in this exact shape: "
        '{"recommendations": [{"title": "Song Name", "artist": "Artist Name"}, ...]} '
        f"Include exactly {limit} recommendations."
    )
    avoid_text = _format_history(avoid or [])
    user_prompt = f"Download history (most recent first):\n{history_text}\n\n"
    if avoid_text:
        user_prompt += (
            "The user disliked these suggestions; avoid them and similar songs:\n"
            f"{avoid_text}\n\n"
        )
    user_prompt += f"Recommend {limit} songs as JSON."

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    # OpenRouter rankings / attribution (optional).
    if "openrouter.ai" in url:
        referer = os.getenv("LLM_HTTP_REFERER", "https://t.me/hiit_radio_bot").strip()
        title = os.getenv("LLM_APP_TITLE", "HiiT Radio Bot").strip()
        if referer:
            headers["HTTP-Referer"] = referer
        if title:
            headers["X-Title"] = title

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.8,
    }
    # Some OpenRouter free models (e.g. tencent/hy3:free) expect this.
    if _truthy_env("LLM_REASONING") or ":free" in model or model.startswith("tencent/"):
        payload["reasoning"] = {"enabled": True}

    timeout_sec = int(os.getenv("LLM_TIMEOUT", "90") or 90)
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                url, headers=headers, json=payload,
                timeout=aiohttp.ClientTimeout(total=timeout_sec),
            ) as resp:
                body = await resp.text()
                if resp.status != 200:
                    logger.error(
                        "LLM API %s model=%r url=%s: %s",
                        resp.status, model, _log_url(url), body[:500],
                    )
                    return None, usage
                data = json.loads(body)
    except Exception as e:
        logger.error("LLM request failed (%s): %s", _log_url(url), e, exc_info=True)
        return None, usage

    api_usage = data.get("usage") or {}
    usage["prompt_tokens"] = api_usage.get("prompt_tokens", 0) or 0
    usage["completion_tokens"] = api_usage.get("completion_tokens", 0) or 0
    usage["total_tokens"] = api_usage.get("total_tokens", 0) or (
        usage["prompt_tokens"] + usage["completion_tokens"]
    )

    try:
        content = _message_text(data["choices"][0]["message"])
    except (KeyError, IndexError, TypeError):
        logger.error("LLM response missing choices/message")
        return None, usage

    recs = _parse_recommendations(content, limit)
    if not recs:
        logger.error(f"LLM returned no parseable recommendations: {content[:300]}")
        return None, usage

    known = _history_keys(history)
    filtered = []
    seen = set()
    for rec in recs:
        key = _normalize_key(rec["title"], rec.get("artist"))
        if key in known or key in seen:
            continue
        seen.add(key)
        filtered.append(rec)
    result = filtered[:limit]
    usage["success"] = True
    usage["recommendations_count"] = len(result)
    return result, usage


async def recommend_similar(title, artist, limit=8):
    """Suggest tracks similar to a seed song. Returns (recs, usage) like recommend_songs."""
    model = os.getenv("LLM_MODEL", "gpt-4o-mini").strip()
    usage = {
        "model": model,
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_tokens": 0,
        "success": False,
        "recommendations_count": 0,
    }
    if not is_configured():
        return None, usage

    seed_title = (title or "").strip()
    seed_artist = (artist or "").strip()
    if not seed_title:
        usage["success"] = True
        return [], usage

    api_base = _api_base()
    api_key = _api_key()
    url = _completions_url(api_base)

    system_prompt = (
        "You are a music recommendation assistant. "
        "Given one seed track, suggest similar songs listeners would enjoy next. "
        "Do not include the seed track itself. Prefer real, well-known recordings. "
        "Respond with ONLY valid JSON in this exact shape: "
        '{"recommendations": [{"title": "Song Name", "artist": "Artist Name"}, ...]} '
        f"Include exactly {limit} recommendations."
    )
    user_prompt = (
        f'Seed track: "{seed_title}"'
        + (f' by "{seed_artist}"' if seed_artist else "")
        + f"\n\nRecommend {limit} similar songs as JSON."
    )

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    if "openrouter.ai" in url:
        referer = os.getenv("LLM_HTTP_REFERER", "https://t.me/hiit_radio_bot").strip()
        app_title = os.getenv("LLM_APP_TITLE", "HiiT Radio Bot").strip()
        if referer:
            headers["HTTP-Referer"] = referer
        if app_title:
            headers["X-Title"] = app_title

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.75,
    }
    if _truthy_env("LLM_REASONING") or ":free" in model or model.startswith("tencent/"):
        payload["reasoning"] = {"enabled": True}

    timeout_sec = int(os.getenv("LLM_TIMEOUT", "90") or 90)
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                url, headers=headers, json=payload,
                timeout=aiohttp.ClientTimeout(total=timeout_sec),
            ) as resp:
                body = await resp.text()
                if resp.status != 200:
                    logger.error(
                        "LLM similar API %s model=%r url=%s: %s",
                        resp.status, model, _log_url(url), body[:500],
                    )
                    return None, usage
                data = json.loads(body)
    except Exception as e:
        logger.error("LLM similar request failed (%s): %s", _log_url(url), e, exc_info=True)
        return None, usage

    api_usage = data.get("usage") or {}
    usage["prompt_tokens"] = api_usage.get("prompt_tokens", 0) or 0
    usage["completion_tokens"] = api_usage.get("completion_tokens", 0) or 0
    usage["total_tokens"] = api_usage.get("total_tokens", 0) or (
        usage["prompt_tokens"] + usage["completion_tokens"]
    )

    try:
        content = _message_text(data["choices"][0]["message"])
    except (KeyError, IndexError, TypeError):
        logger.error("LLM similar response missing choices/message")
        return None, usage

    recs = _parse_recommendations(content, limit)
    if not recs:
        logger.error(f"LLM similar returned no parseable recommendations: {content[:300]}")
        return None, usage

    seed_key = _normalize_key(seed_title, seed_artist)
    filtered = []
    seen = set()
    for rec in recs:
        key = _normalize_key(rec["title"], rec.get("artist"))
        if key == seed_key or key in seen:
            continue
        if seed_title and key[0] == seed_key[0] and not key[1]:
            continue
        seen.add(key)
        filtered.append(rec)
    result = filtered[:limit]
    usage["success"] = True
    usage["recommendations_count"] = len(result)
    return result, usage


_LANG_NAMES = {
    "fa": "Persian (Farsi)",
    "en": "English",
    "fr": "French",
    "es": "Spanish",
    "ru": "Russian",
    "it": "Italian",
}


async def _chat_text(system_prompt, user_prompt, *, temperature=0.5):
    """Low-level chat completion; returns assistant text or None."""
    if not is_configured():
        return None
    model = os.getenv("LLM_MODEL", "gpt-4o-mini").strip()
    api_base = _api_base()
    api_key = _api_key()
    url = _completions_url(api_base)
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    if "openrouter.ai" in url:
        referer = os.getenv("LLM_HTTP_REFERER", "https://t.me/hiit_radio_bot").strip()
        title = os.getenv("LLM_APP_TITLE", "HiiT Radio Bot").strip()
        if referer:
            headers["HTTP-Referer"] = referer
        if title:
            headers["X-Title"] = title
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": temperature,
    }
    if _truthy_env("LLM_REASONING") or ":free" in model or model.startswith("tencent/"):
        payload["reasoning"] = {"enabled": True}
    timeout_sec = int(os.getenv("LLM_TIMEOUT", "90") or 90)
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                url, headers=headers, json=payload,
                timeout=aiohttp.ClientTimeout(total=timeout_sec),
            ) as resp:
                body = await resp.text()
                if resp.status != 200:
                    logger.error(
                        "LLM API %s model=%r url=%s: %s",
                        resp.status, model, _log_url(url), body[:500],
                    )
                    return None
                data = json.loads(body)
    except Exception as e:
        logger.error("LLM request failed (%s): %s", _log_url(url), e, exc_info=True)
        return None
    try:
        content = _message_text(data["choices"][0]["message"])
    except (KeyError, IndexError, TypeError):
        logger.error("LLM response missing choices/message")
        return None
    text = (content or "").strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:\w+)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text).strip()
    return text or None


async def generate_changelog(notes, lang):
    """Turn developer notes into a short user-facing changelog in ``lang``.

    Returns plain text or ``None`` on failure.
    """
    notes = (notes or "").strip()
    if not notes:
        return None
    lang = (lang or "en").strip().lower() or "en"
    lang_name = _LANG_NAMES.get(lang, lang)
    system_prompt = (
        "You write short product update messages for a Telegram music download bot "
        "called HiiT Radio. "
        "Turn raw developer notes into a friendly user-facing “What’s new” blurb. "
        f"Write entirely in {lang_name}. "
        "Use a few short bullet lines or short paragraphs. "
        "Do not use markdown code fences. "
        "Do not invent features that are not in the notes. "
        "Keep it under 1500 characters. "
        "Do not include a title line — only the body."
    )
    user_prompt = (
        f"Developer notes:\n{notes}\n\n"
        f"Write the user-facing update in {lang_name}."
    )
    return await _chat_text(system_prompt, user_prompt, temperature=0.4)


async def summarize_changelog_notes(sections):
    """Merge several batches of changelog notes into one deduplicated set.

    ``sections`` is a list of note texts (oldest first). Returns English
    developer-style notes (bullets) or ``None`` on failure. The result feeds
    ``generate_changelog`` for per-language review.
    """
    parts = [(s or "").strip() for s in (sections or [])]
    parts = [p for p in parts if p]
    if not parts:
        return None
    joined = "\n\n".join(
        f"--- Batch {i} ---\n{text}" for i, text in enumerate(parts, 1)
    )
    system_prompt = (
        "You consolidate release notes for a Telegram music download bot called "
        "HiiT Radio. You receive several batches of changelog notes that were never "
        "sent to users. Merge them into ONE concise list of user-facing changes, "
        "written in English as short bullet lines starting with '- '. "
        "Combine duplicates and items that describe the same feature; when a later "
        "batch changes or fixes an earlier item, keep only the final state. "
        "Drop purely internal items (refactors, CI, tests, admin-only tooling) unless "
        "users would notice them. Order the most important changes first. "
        "Do not invent features that are not in the notes. "
        "Do not use markdown code fences, headings or a title. "
        "Keep it under 1500 characters."
    )
    user_prompt = f"Changelog batches (oldest first):\n\n{joined}"
    return await _chat_text(system_prompt, user_prompt, temperature=0.3)
