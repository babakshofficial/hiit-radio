"""/new: releases from the last two weeks by followed and charting artists.

A refresh asks Deezer for the latest albums of every artist someone follows
plus this week's top chart artists, and keeps those released within
``FEED_DAYS`` in ``release_feed``. It runs from a daily job; ``/new`` only
reads the table and starts a background refresh when it is stale, so the
command never waits on dozens of Deezer calls.
"""

from __future__ import annotations

import asyncio
import logging
import re
import time
from datetime import datetime, timedelta, timezone

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

import catalog
import messages as msg

logger = logging.getLogger(__name__)

FEED_DAYS = 14
CHART_ARTISTS = 20
ALBUMS_PER_ARTIST = 10
STALE_SEC = 36 * 3600
SHOW = 15
_CALL_GAP = 1.0  # seconds between Deezer calls

_state = {"last_refresh": None, "running": False}
_artist_ids: dict[str, str | None] = {}  # normalized name -> Deezer id (None = no match)


def _norm(name: str) -> str:
    return " ".join((name or "").lower().split())


def primary_artist(name: str) -> str:
    """'A & B', 'A, B', 'A feat. B', 'A x B' -> 'A'."""
    head = re.split(r"\s*(?:&|,|/|\bfeat\.?|\bft\.?|\bx\b|\bwith\b)\s*", name or "", maxsplit=1,
                    flags=re.IGNORECASE)[0]
    return head.strip().rstrip("([{-– ").strip()


def oldest_date(now: float | None = None) -> str:
    now = time.time() if now is None else now
    day = datetime.fromtimestamp(now, timezone.utc).date() - timedelta(days=FEED_DAYS)
    return day.isoformat()


async def _deezer(path: str, **params) -> dict:
    return await asyncio.to_thread(catalog._deezer_get, path, **params)


async def find_artist_id(name: str) -> str | None:
    """Deezer artist id whose name matches ``name`` exactly (case-insensitive)."""
    key = _norm(name)
    if not key:
        return None
    if key in _artist_ids:
        return _artist_ids[key]
    try:
        data = await _deezer("/search/artist", q=name, limit=5)
    except Exception as exc:
        logger.warning("New releases: artist search failed for %r: %s", name, exc)
        return None
    found = None
    for item in data.get("data") or []:
        if _norm(item.get("name")) == key:
            found = str(item.get("id"))
            break
    _artist_ids[key] = found
    return found


async def _artists(db) -> dict[str, str]:
    """Deezer artist id -> display name, followed artists first."""
    artists = {str(aid): name for aid, name in db.list_followed_artists_distinct() if aid}
    for row in db.get_top_artists(period="week", limit=CHART_ARTISTS):
        name = primary_artist(row.get("artist") or "")
        if not name or name.lower() in {n.lower() for n in artists.values()}:
            continue
        artist_id = await find_artist_id(name)
        await asyncio.sleep(_CALL_GAP)
        if artist_id and artist_id not in artists:
            artists[artist_id] = name
    return artists


async def refresh(db, now: float | None = None) -> int:
    """Rebuild the feed. Returns how many recent releases were stored."""
    if _state["running"]:
        return 0
    _state["running"] = True
    try:
        cutoff = oldest_date(now)
        rows = []
        for artist_id, name in (await _artists(db)).items():
            try:
                albums = await catalog.fetch_artist_latest_albums(artist_id, limit=ALBUMS_PER_ARTIST)
            except Exception as exc:
                logger.warning("New releases: albums failed for artist %s: %s", artist_id, exc)
                albums = []
            for album in albums:
                date = (album.get("release_date") or "")[:10]
                album_id = str(album.get("id") or "")
                if not album_id or len(date) != 10 or date < cutoff:
                    continue
                rows.append({
                    "album_id": album_id,
                    "artist_id": artist_id,
                    "artist_name": name,
                    "title": album.get("title") or "",
                    "release_date": date,
                    "record_type": album.get("record_type"),
                    "link": album.get("link") or f"https://www.deezer.com/album/{album_id}",
                })
            await asyncio.sleep(_CALL_GAP)
        if rows:
            db.upsert_release_feed(rows)
        db.prune_release_feed(cutoff)
        _state["last_refresh"] = time.time()
        logger.info("New releases: %d recent releases stored", len(rows))
        return len(rows)
    finally:
        _state["running"] = False


def is_stale(now: float | None = None) -> bool:
    last = _state["last_refresh"]
    now = time.time() if now is None else now
    return last is None or now - last > STALE_SEC


def _type_label(record_type: str | None) -> str:
    return {"single": "🎵", "ep": "💽", "album": "💿"}.get((record_type or "").lower(), "💿")


def feed_view(db, back_row) -> tuple[str, InlineKeyboardMarkup]:
    rows = db.list_release_feed(oldest_date(), limit=SHOW)
    buttons = []
    if not rows:
        key = "new_releases_loading" if (_state["running"] or is_stale()) else "new_releases_empty"
        text = msg.t(key, days=FEED_DAYS)
    else:
        lines = [msg.t("new_releases_header", days=FEED_DAYS), ""]
        for r in rows:
            icon = _type_label(r.get("record_type"))
            lines.append(f"{icon} {r['title']} — {r['artist_name']} ({r['release_date']})")
            buttons.append([InlineKeyboardButton(
                f"{icon} {r['title']} — {r['artist_name']}"[:60],
                callback_data=f"newrel:{r['link'][:50]}",
            )])
        text = "\n".join(lines)
    buttons.append(back_row())
    return text, InlineKeyboardMarkup(buttons)
