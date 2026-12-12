"""/browse: Deezer genre charts — pick a genre, see its top tracks, download.

Deezer has no Persian genre, so this covers its global genres only. Genre
lists are cached for a day and chart tracks for an hour; a built-in genre
list is used when Deezer can't be reached.
"""

from __future__ import annotations

import asyncio
import copy
import logging
import time

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

import catalog
import messages as msg

logger = logging.getLogger(__name__)

PREFIX = "brw"
TOP_N = 10
GENRE_TTL = 24 * 3600
CHART_TTL = 3600
# Used when /genre can't be fetched. Kids and "All" are left out on purpose.
FALLBACK_GENRES = [
    (132, "Pop"), (116, "Rap/Hip Hop"), (152, "Rock"), (113, "Dance"), (165, "R&B"),
    (85, "Alternative"), (106, "Electro"), (466, "Folk"), (144, "Reggae"), (129, "Jazz"),
    (84, "Country"), (98, "Classical"), (173, "Films/Games"), (464, "Metal"),
    (169, "Soul & Funk"), (2, "African Music"), (16, "Asian Music"), (153, "Blues"),
    (75, "Brazilian Music"), (81, "Indian Music"), (197, "Latin Music"),
]
_SKIP_GENRES = {0, 95}  # All, Kids
_cache: dict = {}


def _cached(key, ttl):
    hit = _cache.get(key)
    if hit and time.time() - hit[0] < ttl:
        return hit[1]
    return None


async def genres() -> list[tuple[int, str]]:
    hit = _cached("genres", GENRE_TTL)
    if hit is not None:
        return hit
    try:
        data = await asyncio.to_thread(catalog._deezer_get, "/genre")
        result = [
            (int(g["id"]), g["name"]) for g in data.get("data") or []
            if int(g.get("id", 0)) not in _SKIP_GENRES and g.get("name")
        ]
    except Exception as exc:
        logger.warning("Browse: genre list failed: %s", exc)
        result = []
    result = result or FALLBACK_GENRES
    _cache["genres"] = (time.time(), result)
    return result


async def genre_tracks(genre_id: int) -> list:
    """Top chart tracks for a genre as TrackMetadata (empty on failure)."""
    key = ("chart", int(genre_id))
    hit = _cached(key, CHART_TTL)
    if hit is not None:
        return hit
    try:
        data = await asyncio.to_thread(
            catalog._deezer_get, f"/chart/{int(genre_id)}/tracks", limit=TOP_N,
        )
    except Exception as exc:
        logger.warning("Browse: chart for genre %s failed: %s", genre_id, exc)
        return []
    tracks = [catalog._deezer_track_meta(item) for item in data.get("data") or []]
    tracks = [t for t in tracks if t.title]
    _cache[key] = (time.time(), tracks)
    return tracks


async def genre_name(genre_id: int) -> str:
    return dict(await genres()).get(int(genre_id), str(genre_id))


async def genres_view(back_row) -> tuple[str, InlineKeyboardMarkup]:
    items = await genres()
    rows = []
    for i in range(0, len(items), 2):
        rows.append([
            InlineKeyboardButton(name, callback_data=f"{PREFIX}:g:{gid}")
            for gid, name in items[i:i + 2]
        ])
    rows.append(back_row())
    return msg.t("browse_header"), InlineKeyboardMarkup(rows)


async def genre_view(context, genre_id: int) -> tuple[str, InlineKeyboardMarkup]:
    """Top tracks of one genre; remembers them for the download buttons."""
    tracks = await genre_tracks(genre_id)
    name = await genre_name(genre_id)
    back = [InlineKeyboardButton(msg.t("browse_btn_genres"), callback_data=f"{PREFIX}:list")]
    if not tracks:
        return msg.t("browse_empty", genre=name), InlineKeyboardMarkup([back])
    context.user_data["browse_cache"] = {"genre": int(genre_id), "tracks": tracks}
    lines = [msg.t("browse_genre_header", genre=name), ""]
    rows = []
    for i, t in enumerate(tracks, 1):
        lines.append(f"{i}. {t.title} — {t.artist or msg.t('unknown')}")
        rows.append([InlineKeyboardButton(
            msg.btn_download(t.title, i), callback_data=f"{PREFIX}:t:{i}",
        )])
    rows.append([InlineKeyboardButton(
        msg.t("browse_btn_all", count=len(tracks)), callback_data=f"{PREFIX}:all:{int(genre_id)}",
    )])
    rows.append(back)
    return "\n".join(lines), InlineKeyboardMarkup(rows)


def picked_track(context, index: str):
    cache = context.user_data.get("browse_cache") or {}
    try:
        # A copy: the download flow may set fields on it, and charts are shared.
        return copy.copy(cache.get("tracks", [])[int(index) - 1])
    except (IndexError, TypeError, ValueError):
        return None


async def all_tracks(genre_id: int) -> list:
    return [copy.copy(t) for t in await genre_tracks(genre_id)]
