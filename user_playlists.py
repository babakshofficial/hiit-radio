"""User playlists: create, add tracks, reorder, share by link, follow, download all."""

from __future__ import annotations

import logging
import os
import secrets
import time

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

import entitlements
import messages as msg
from cache_manager import content_key
from recommendations import resolve_track_ref_full

logger = logging.getLogger(__name__)

PREFIX = "upl"
INPUT_NAME = "upl_name"
INPUT_RENAME = "upl_rename"
START_PREFIX = "pl_"

FREE_MAX_PLAYLISTS = int(os.getenv("PLAYLIST_FREE_MAX", "5"))
FREE_MAX_TRACKS = int(os.getenv("PLAYLIST_FREE_MAX_TRACKS", "50"))
PREMIUM_MAX_PLAYLISTS = int(os.getenv("PLAYLIST_PREMIUM_MAX", "50"))
PREMIUM_MAX_TRACKS = int(os.getenv("PLAYLIST_PREMIUM_MAX_TRACKS", "200"))
NAME_MAX = 64
PAGE_SIZE = 20

_DEPS: dict = {}


def init(**deps):
    """deps: user_manager, download_tracks(update, context, tracks, name), back_row()."""
    _DEPS.update(deps)


def _db():
    return _DEPS["user_manager"].database


def _back_row():
    fn = _DEPS.get("back_row")
    return fn() if fn else [InlineKeyboardButton(msg.t("menu_back"), callback_data="menu:back")]


def limits(user_id) -> tuple[int, int]:
    """(max playlists, max tracks per playlist) for the user's tier."""
    if entitlements.is_admin(user_id):
        return PREMIUM_MAX_PLAYLISTS, PREMIUM_MAX_TRACKS
    tier = entitlements.resolve_tier(_db(), user_id)[0]
    if tier == entitlements.TIER_FREE:
        return FREE_MAX_PLAYLISTS, FREE_MAX_TRACKS
    return PREMIUM_MAX_PLAYLISTS, PREMIUM_MAX_TRACKS


def is_input(pending) -> bool:
    return bool(pending) and pending.get("kind") in (INPUT_NAME, INPUT_RENAME)


def share_link(bot_username: str, playlist: dict) -> str:
    return f"https://t.me/{bot_username}?start={START_PREFIX}{playlist['share_token']}"


def parse_start_payload(args) -> str | None:
    """Return the share token from a ``/start pl_<token>`` payload, else None."""
    if not args:
        return None
    raw = str(args[0] or "")
    if not raw.startswith(START_PREFIX):
        return None
    token = raw[len(START_PREFIX):]
    return token if token and token.isalnum() and len(token) <= 32 else None


def _clean_name(text: str) -> str:
    name = " ".join((text or "").split())
    return name[:NAME_MAX]


def _can_view(playlist: dict | None, user_id) -> bool:
    if not playlist:
        return False
    return str(playlist["owner_id"]) == str(user_id) or bool(playlist["is_public"])


def _owned(playlist_id, user_id) -> dict | None:
    try:
        playlist = _db().get_playlist(int(playlist_id))
    except (TypeError, ValueError):
        return None
    if playlist and str(playlist["owner_id"]) == str(user_id):
        return playlist
    return None


async def _show(query_or_message, text, markup, *, edit=True):
    """Edit the callback's message in place when possible, else reply."""
    if edit and hasattr(query_or_message, "edit_message_text"):
        try:
            await query_or_message.edit_message_text(text, reply_markup=markup)
            return
        except Exception:
            pass
    message = getattr(query_or_message, "message", None) or query_or_message
    await message.reply_text(text, reply_markup=markup)


# --- Views ------------------------------------------------------------------

def _list_view(user_id) -> tuple[str, InlineKeyboardMarkup]:
    db = _db()
    own = db.list_playlists(user_id)
    followed = db.list_followed_playlists(user_id)
    max_lists, _ = limits(user_id)
    rows = []
    if not own and not followed:
        text = msg.t("upl_empty")
    else:
        text = msg.t("upl_header", count=len(own), max=max_lists)
    for p in own:
        icon = "🌐" if p["is_public"] else "🎵"
        rows.append([InlineKeyboardButton(
            f"{icon} {p['name']} ({p['track_count']})", callback_data=f"{PREFIX}:v:{p['id']}",
        )])
    for p in followed:
        rows.append([InlineKeyboardButton(
            f"⭐ {p['name']} ({p['track_count']})", callback_data=f"{PREFIX}:v:{p['id']}",
        )])
    rows.append([InlineKeyboardButton(msg.t("upl_btn_new"), callback_data=f"{PREFIX}:new")])
    rows.append(_back_row())
    return text, InlineKeyboardMarkup(rows)


def _playlist_view(playlist: dict, user_id, page: int = 0) -> tuple[str, InlineKeyboardMarkup]:
    db = _db()
    items = db.list_playlist_items(playlist["id"])
    owner = str(playlist["owner_id"]) == str(user_id)
    pages = max((len(items) + PAGE_SIZE - 1) // PAGE_SIZE, 1)
    page = min(max(page, 0), pages - 1)
    start = page * PAGE_SIZE
    lines = [msg.t(
        "upl_view_header", name=playlist["name"], count=len(items),
        visibility=msg.t("upl_public" if playlist["is_public"] else "upl_private"),
    )]
    if playlist.get("follower_count"):
        lines.append(msg.t("upl_followers", count=playlist["follower_count"]))
    lines.append("")
    if not items:
        lines.append(msg.t("upl_no_tracks"))
    for n, item in enumerate(items[start:start + PAGE_SIZE], start + 1):
        lines.append(f"{n}. {item['title']} — {item.get('artist') or msg.t('unknown')}")
    if pages > 1:
        lines.append("")
        lines.append(msg.t("upl_page", page=page + 1, pages=pages))

    pid = playlist["id"]
    rows = []
    if items:
        rows.append([InlineKeyboardButton(msg.t("upl_btn_download"), callback_data=f"{PREFIX}:dl:{pid}")])
    if owner:
        rows.append([
            InlineKeyboardButton(msg.t("upl_btn_edit"), callback_data=f"{PREFIX}:e:{pid}:0"),
            InlineKeyboardButton(msg.t("upl_btn_rename"), callback_data=f"{PREFIX}:ren:{pid}"),
        ])
        rows.append([
            InlineKeyboardButton(
                msg.t("upl_btn_make_private" if playlist["is_public"] else "upl_btn_make_public"),
                callback_data=f"{PREFIX}:{'priv' if playlist['is_public'] else 'pub'}:{pid}",
            ),
            InlineKeyboardButton(msg.t("upl_btn_share"), callback_data=f"{PREFIX}:sh:{pid}"),
        ])
        rows.append([InlineKeyboardButton(msg.t("upl_btn_delete"), callback_data=f"{PREFIX}:del:{pid}")])
    elif db.is_following_playlist(user_id, pid):
        rows.append([InlineKeyboardButton(msg.t("upl_btn_unfollow"), callback_data=f"{PREFIX}:unf:{pid}")])
    else:
        rows.append([InlineKeyboardButton(msg.t("upl_btn_follow"), callback_data=f"{PREFIX}:fo:{pid}")])
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton("◀️", callback_data=f"{PREFIX}:v:{pid}:{page - 1}"))
    if page + 1 < pages:
        nav.append(InlineKeyboardButton("▶️", callback_data=f"{PREFIX}:v:{pid}:{page + 1}"))
    if nav:
        rows.append(nav)
    rows.append([InlineKeyboardButton(msg.t("upl_btn_all"), callback_data=f"{PREFIX}:list")])
    return "\n".join(lines), InlineKeyboardMarkup(rows)


def _edit_view(playlist: dict, page: int = 0) -> tuple[str, InlineKeyboardMarkup]:
    items = _db().list_playlist_items(playlist["id"])
    pages = max((len(items) + PAGE_SIZE - 1) // PAGE_SIZE, 1)
    page = min(max(page, 0), pages - 1)
    start = page * PAGE_SIZE
    rows = []
    for n, item in enumerate(items[start:start + PAGE_SIZE], start + 1):
        label = f"{n}. {item['title']}"[:40]
        iid = item["id"]
        rows.append([
            InlineKeyboardButton(label, callback_data=f"{PREFIX}:e:{playlist['id']}:{page}"),
        ])
        rows.append([
            InlineKeyboardButton("⬆️", callback_data=f"{PREFIX}:up:{iid}:{page}"),
            InlineKeyboardButton("⬇️", callback_data=f"{PREFIX}:dn:{iid}:{page}"),
            InlineKeyboardButton(msg.t("upl_btn_remove"), callback_data=f"{PREFIX}:rm:{iid}:{page}"),
        ])
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton("◀️", callback_data=f"{PREFIX}:e:{playlist['id']}:{page - 1}"))
    if page + 1 < pages:
        nav.append(InlineKeyboardButton("▶️", callback_data=f"{PREFIX}:e:{playlist['id']}:{page + 1}"))
    if nav:
        rows.append(nav)
    rows.append([InlineKeyboardButton(msg.t("upl_btn_done"), callback_data=f"{PREFIX}:v:{playlist['id']}")])
    text = msg.t("upl_edit_header", name=playlist["name"]) if items else msg.t("upl_no_tracks")
    return text, InlineKeyboardMarkup(rows)


def _picker_view(user_id, token) -> tuple[str, InlineKeyboardMarkup]:
    rows = []
    for p in _db().list_playlists(user_id):
        rows.append([InlineKeyboardButton(
            f"🎵 {p['name']} ({p['track_count']})", callback_data=f"{PREFIX}:put:{p['id']}:{token}",
        )])
    rows.append([InlineKeyboardButton(msg.t("upl_btn_new"), callback_data=f"{PREFIX}:new:{token}")])
    return msg.t("upl_pick"), InlineKeyboardMarkup(rows)


# --- Entry points -------------------------------------------------------------

async def show_list(message, user_id):
    text, markup = _list_view(user_id)
    await message.reply_text(text, reply_markup=markup)


async def open_shared(message, user_id, share_token) -> bool:
    """Handle ``/start pl_<token>``. Returns True when a playlist was shown."""
    playlist = _db().get_playlist_by_token(share_token)
    if not _can_view(playlist, user_id):
        await message.reply_text(msg.t("upl_not_found"))
        return False
    text, markup = _playlist_view(playlist, user_id)
    await message.reply_text(text, reply_markup=markup)
    return True


def _create(user_id, name) -> tuple[dict | None, str | None]:
    """Create a playlist. Returns (playlist, error message key)."""
    name = _clean_name(name)
    if not name:
        return None, "upl_name_empty"
    max_lists, _ = limits(user_id)
    db = _db()
    if db.count_playlists(user_id) >= max_lists:
        return None, "upl_limit_playlists"
    pid = db.create_playlist(user_id, name, secrets.token_hex(6))
    return db.get_playlist(pid), None


def _add_track(user_id, playlist: dict, token) -> str:
    """Add the track behind a track-ref token. Returns a status message."""
    ref = resolve_track_ref_full(token) if token else None
    if not ref or not ref.get("title"):
        return msg.t("upl_track_expired")
    title, artist = ref["title"], ref.get("artist") or ""
    _, max_tracks = limits(user_id)
    status = _db().add_playlist_item(
        playlist["id"], title, artist or None, ref.get("album"),
        content_key(title, artist, ""), max_tracks,
    )
    if status == "exists":
        return msg.t("upl_track_exists", name=playlist["name"])
    if status == "full":
        return msg.t("upl_limit_tracks", max=max_tracks)
    return msg.t("upl_track_added", title=title, name=playlist["name"])


async def on_text(update, context, pending) -> None:
    """Handle the name typed after New playlist / Rename."""
    message = update.effective_message
    user_id = update.effective_user.id
    data = pending.get("data") or {}
    context.user_data.pop("await_input", None)
    name = _clean_name(message.text or "")
    if pending.get("kind") == INPUT_RENAME:
        playlist = _owned(data.get("id"), user_id)
        if not playlist:
            await message.reply_text(msg.t("upl_not_found"))
            return
        if not name:
            await message.reply_text(msg.t("upl_name_empty"))
            return
        _db().rename_playlist(playlist["id"], name)
        playlist = _db().get_playlist(playlist["id"])
        text, markup = _playlist_view(playlist, user_id)
        await message.reply_text(f"{msg.t('upl_renamed')}\n\n{text}", reply_markup=markup)
        return

    playlist, err = _create(user_id, name)
    if err:
        await message.reply_text(msg.t(err, max=limits(user_id)[0]))
        return
    note = msg.t("upl_created", name=playlist["name"])
    if data.get("token"):
        note = f"{note}\n{_add_track(user_id, playlist, data['token'])}"
        playlist = _db().get_playlist(playlist["id"])
    text, markup = _playlist_view(playlist, user_id)
    await message.reply_text(f"{note}\n\n{text}", reply_markup=markup)


def _int(parts, i, default=0):
    try:
        return int(parts[i])
    except (IndexError, TypeError, ValueError):
        return default


async def on_callback(update, context) -> None:
    query = update.callback_query
    user_id = update.effective_user.id
    parts = (query.data or "").split(":")
    action = parts[1] if len(parts) > 1 else "list"
    db = _db()

    if action == "list":
        text, markup = _list_view(user_id)
        await _show(query, text, markup)
        return

    if action == "new":
        token = parts[2] if len(parts) > 2 else None
        max_lists, _ = limits(user_id)
        if db.count_playlists(user_id) >= max_lists:
            await query.message.reply_text(msg.t("upl_limit_playlists", max=max_lists))
            return
        context.user_data["await_input"] = {
            "kind": INPUT_NAME, "data": {"token": token}, "ts": time.time(),
        }
        await query.message.reply_text(msg.t("upl_ask_name"))
        return

    if action == "add":
        token = parts[2] if len(parts) > 2 else ""
        if not resolve_track_ref_full(token):
            await query.message.reply_text(msg.t("upl_track_expired"))
            return
        text, markup = _picker_view(user_id, token)
        await query.message.reply_text(text, reply_markup=markup)
        return

    if action == "put":
        playlist = _owned(_int(parts, 2), user_id)
        if not playlist:
            await query.message.reply_text(msg.t("upl_not_found"))
            return
        status = _add_track(user_id, playlist, parts[3] if len(parts) > 3 else "")
        await _show(query, status, None)
        return

    if action == "v":
        playlist = db.get_playlist(_int(parts, 2))
        if not _can_view(playlist, user_id):
            await query.message.reply_text(msg.t("upl_not_found"))
            return
        text, markup = _playlist_view(playlist, user_id, _int(parts, 3))
        await _show(query, text, markup)
        return

    if action == "dl":
        playlist = db.get_playlist(_int(parts, 2))
        if not _can_view(playlist, user_id):
            await query.message.reply_text(msg.t("upl_not_found"))
            return
        items = db.list_playlist_items(playlist["id"])
        if not items:
            await query.message.reply_text(msg.t("upl_no_tracks"))
            return
        await _DEPS["download_tracks"](update, context, items, playlist["name"])
        return

    if action == "fo" or action == "unf":
        playlist = db.get_playlist(_int(parts, 2))
        if not playlist or not playlist["is_public"] or str(playlist["owner_id"]) == str(user_id):
            await query.message.reply_text(msg.t("upl_not_found"))
            return
        if action == "fo":
            db.follow_playlist(user_id, playlist["id"])
        else:
            db.unfollow_playlist(user_id, playlist["id"])
        playlist = db.get_playlist(playlist["id"])
        text, markup = _playlist_view(playlist, user_id)
        await _show(query, text, markup)
        return

    # Everything below changes a playlist: owner only.
    if action in ("up", "dn", "rm"):
        item = db.get_playlist_item(_int(parts, 2))
        playlist = _owned(item["playlist_id"], user_id) if item else None
        if not playlist:
            await query.message.reply_text(msg.t("upl_not_found"))
            return
        if action == "rm":
            db.remove_playlist_item(item["id"])
        else:
            db.move_playlist_item(item["id"], -1 if action == "up" else 1)
        text, markup = _edit_view(playlist, _int(parts, 3))
        await _show(query, text, markup)
        return

    playlist = _owned(_int(parts, 2), user_id)
    if not playlist:
        await query.message.reply_text(msg.t("upl_not_found"))
        return
    pid = playlist["id"]

    if action == "e":
        text, markup = _edit_view(playlist, _int(parts, 3))
        await _show(query, text, markup)
        return

    if action == "ren":
        context.user_data["await_input"] = {
            "kind": INPUT_RENAME, "data": {"id": pid}, "ts": time.time(),
        }
        await query.message.reply_text(msg.t("upl_ask_rename", name=playlist["name"]))
        return

    if action in ("pub", "priv"):
        db.set_playlist_public(pid, action == "pub")
        text, markup = _playlist_view(db.get_playlist(pid), user_id)
        await _show(query, text, markup)
        return

    if action == "sh":
        if not playlist["is_public"]:
            db.set_playlist_public(pid, True)
        link = share_link(context.bot.username, playlist)
        await query.message.reply_text(msg.t("upl_share", name=playlist["name"], link=link))
        return

    if action == "del":
        markup = InlineKeyboardMarkup([[
            InlineKeyboardButton(msg.t("upl_btn_delete_yes"), callback_data=f"{PREFIX}:delok:{pid}"),
            InlineKeyboardButton(msg.t("upl_btn_delete_no"), callback_data=f"{PREFIX}:v:{pid}"),
        ]])
        await _show(query, msg.t("upl_delete_confirm", name=playlist["name"]), markup)
        return

    if action == "delok":
        db.delete_playlist(pid)
        text, markup = _list_view(user_id)
        await _show(query, f"{msg.t('upl_deleted', name=playlist['name'])}\n\n{text}", markup)
        return
