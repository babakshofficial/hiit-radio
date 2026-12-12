"""FastAPI application for HIIT Radio web + Mini App."""

from __future__ import annotations

import asyncio
import hmac
import logging
import os
from typing import Literal, Optional

from fastapi import Depends, FastAPI, File, Header, HTTPException, Query, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from telegram.error import RetryAfter

from api import auth, config
from api.auth import get_current_user, require_admin
from api.deps import get_bot, get_db, get_user_manager, ydl_opts_factory
from api.jobs import jobs
from downloader import (
    cookie_jar_status,
    filter_cookie_jar,
    invalidate_youtube_auth_probe,
    write_private_file,
)
from metadata import TrackMetadata

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

_DOCS = config.API_DOCS_ENABLED
app = FastAPI(
    title="HIIT Radio API",
    version="1.0.0",
    docs_url="/docs" if _DOCS else None,
    redoc_url="/redoc" if _DOCS else None,
    openapi_url="/openapi.json" if _DOCS else None,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class WebAppAuthBody(BaseModel):
    initData: str


class LoginWidgetBody(BaseModel):
    id: int
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    username: Optional[str] = None
    photo_url: Optional[str] = None
    auth_date: int
    hash: str


class ResolveBody(BaseModel):
    query: str = Field(min_length=1, max_length=2000)


class JobBody(BaseModel):
    query: str = Field(min_length=1, max_length=2000)


class FavBody(BaseModel):
    title: str = Field(min_length=1, max_length=500)
    artist: Optional[str] = Field(default=None, max_length=500)
    album: Optional[str] = Field(default=None, max_length=500)
    content_key: Optional[str] = Field(default=None, max_length=128)


class InvoiceBody(BaseModel):
    kind: str


class AdminGrantBody(BaseModel):
    user_id: str = Field(pattern=r"^\d{1,20}$")
    tier: Literal["premium", "unlimited"] = "premium"
    days: int = Field(default=30, ge=1, le=3650)


class AdminTopupBody(BaseModel):
    user_id: str = Field(pattern=r"^\d{1,20}$")
    amount: Optional[int] = Field(default=None, ge=1, le=10000)


class AdminBroadcastBody(BaseModel):
    message: str = Field(min_length=1, max_length=4000)


class AgentReplyBody(BaseModel):
    message: str = Field(min_length=1, max_length=3500)


_COOKIE_UPLOAD_MAX_BYTES = 2 * 1024 * 1024


def require_agent_secret(
    x_agent_secret: Optional[str] = Header(default=None),
):
    """Shared-secret auth for the external support-agent report API."""
    expected = os.getenv("AGENT_REPORT_SECRET", "").strip()
    if not expected:
        raise HTTPException(503, "Agent report API is not configured")
    provided = x_agent_secret or ""
    if not hmac.compare_digest(provided.encode(), expected.encode()):
        raise HTTPException(401, "Invalid agent secret")
    return True


def _touch(user: dict, *, language_code: str | None = None):
    um = get_user_manager()
    um.touch_user(
        user["id"],
        username=user.get("username"),
        first_name=user.get("first_name"),
    )
    if language_code and not um.get_language(user["id"]):
        from locales import normalize_lang
        lang = normalize_lang(language_code)
        if lang:
            um.set_language(user["id"], lang)


def _allowed_file_path(path: str) -> bool:
    path = os.path.realpath(path)
    roots = [
        os.path.realpath(config.CACHE_DIR),
        os.path.realpath(str(config.ROOT / "downloads")),
        os.path.realpath(str(config.ROOT / os.getenv("USER_MUSIC_DIR", "user_music"))),
    ]
    for root in roots:
        if os.path.isdir(root) and (path == root or path.startswith(root + os.sep)):
            return True
    return False


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/auth/telegram-webapp")
async def auth_webapp(body: WebAppAuthBody):
    parsed = auth.validate_webapp_init_data(body.initData)
    user = parsed["user"]
    um = get_user_manager()
    _touch(user, language_code=user.get("language_code"))
    token = auth.issue_token(user)
    return {
        "token": token,
        "user": {
            "id": str(user["id"]),
            "username": user.get("username"),
            "first_name": user.get("first_name"),
            "last_name": user.get("last_name"),
            "photo_url": user.get("photo_url"),
            "is_admin": bool(config.ADMIN_ID) and str(user["id"]) == str(config.ADMIN_ID),
        },
    }


@app.post("/auth/telegram-login")
async def auth_login(body: LoginWidgetBody):
    parsed = auth.validate_login_widget(body.model_dump())
    user = parsed["user"]
    um = get_user_manager()
    _touch(user)
    token = auth.issue_token(user)
    return {
        "token": token,
        "user": {
            "id": str(user["id"]),
            "username": user.get("username"),
            "first_name": user.get("first_name"),
            "last_name": user.get("last_name"),
            "photo_url": user.get("photo_url"),
            "is_admin": bool(config.ADMIN_ID) and str(user["id"]) == str(config.ADMIN_ID),
        },
    }


@app.get("/me")
async def me(user=Depends(get_current_user)):
    import entitlements

    _touch(user)
    snap = entitlements.status_snapshot(get_db(), user["id"])
    return {
        "user": user,
        "quota": snap,
        "bot_username": config.BOT_USERNAME,
        "webapp_url": config.WEBAPP_URL,
    }


@app.get("/access")
async def access(user=Depends(get_current_user)):
    import gates

    _touch(user)
    bot = get_bot()
    channel = gates.REQUIRED_CHANNEL_RAW
    if not gates.REQUIRED_CHANNEL:
        return {"allowed": True, "channel": None, "join_url": None}
    if not bot:
        return {"allowed": True, "channel": channel, "join_url": f"https://t.me/{channel.lstrip('@')}", "warning": "no_bot"}
    ok = await gates.is_member(bot, int(user["id"]))
    if ok:
        try:
            import referrals

            referrals.maybe_credit_on_membership(get_db(), user["id"])
        except Exception:
            logger.debug("referral credit skipped", exc_info=True)
    return {
        "allowed": ok,
        "channel": channel,
        "join_url": f"https://t.me/{channel.lstrip('@')}",
    }


@app.post("/resolve")
async def resolve(body: ResolveBody, user=Depends(get_current_user)):
    _touch(user)
    text = body.query.strip()
    name, tracks = await TrackMetadata.create_collection(text, ydl_opts_factory)
    if tracks:
        return {
            "kind": "collection",
            "name": name,
            "tracks": [
                {
                    "title": t.title,
                    "artist": t.artist,
                    "album": t.album,
                    "artwork_url": t.artwork_url,
                    "url": t.url,
                }
                for t in tracks
            ],
        }
    meta = await TrackMetadata.create(text, ydl_opts_factory)
    if not meta.title:
        raise HTTPException(404, "Track not found")
    return {
        "kind": "track",
        "title": meta.title,
        "artist": meta.artist,
        "album": meta.album,
        "artwork_url": meta.artwork_url,
        "preview_url": meta.preview_url,
        "url": meta.url,
        "duration": meta.duration,
    }


@app.post("/jobs/download")
async def start_download(body: JobBody, user=Depends(get_current_user)):
    _touch(user)
    try:
        job = await jobs.create_download(user["id"], body.query)
    except RuntimeError as e:
        if str(e) == "too_many_jobs":
            raise HTTPException(429, "Too many active jobs") from e
        raise
    return job.to_dict()


@app.post("/jobs/playlist")
async def start_playlist(body: JobBody, user=Depends(get_current_user)):
    _touch(user)
    try:
        job = await jobs.create_playlist(user["id"], body.query)
    except RuntimeError as e:
        if str(e) == "too_many_jobs":
            raise HTTPException(429, "Too many active jobs") from e
        raise
    return job.to_dict()


@app.get("/jobs/{job_id}")
async def get_job(job_id: str, user=Depends(get_current_user)):
    job = jobs.get(job_id)
    if not job or job.user_id != user["id"]:
        raise HTTPException(404, "Job not found")
    return job.to_dict()


@app.post("/jobs/{job_id}/cancel")
async def cancel_job(job_id: str, user=Depends(get_current_user)):
    job = jobs.cancel(job_id, user["id"])
    if not job:
        raise HTTPException(404, "Job not found")
    return job.to_dict()


@app.get("/history")
async def history(limit: int = Query(default=30, ge=1), user=Depends(get_current_user)):
    _touch(user)
    rows = get_user_manager().get_user_history(user["id"], limit=min(limit, 100))
    return {"items": rows}


@app.get("/liked")
async def liked(limit: int = Query(default=50, ge=1), user=Depends(get_current_user)):
    _touch(user)
    rows = get_user_manager().list_favorites(user["id"], limit=min(limit, 100))
    return {"items": rows}


@app.post("/liked")
async def add_liked(body: FavBody, user=Depends(get_current_user)):
    from cache_manager import content_key

    _touch(user)
    key = body.content_key or content_key(body.title, body.artist or "", "")
    get_user_manager().add_favorite(user["id"], body.title, body.artist, body.album, key)
    return {"ok": True, "content_key": key}


@app.delete("/liked/{content_key}")
async def remove_liked(content_key: str, user=Depends(get_current_user)):
    _touch(user)
    get_user_manager().remove_favorite(user["id"], content_key)
    return {"ok": True}


# --- Playlists ---


class PlaylistBody(BaseModel):
    name: str = Field(min_length=1, max_length=200)


class PlaylistPatch(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=200)
    is_public: Optional[bool] = None


class PlaylistItemBody(BaseModel):
    title: str = Field(min_length=1, max_length=500)
    artist: Optional[str] = Field(default=None, max_length=500)
    album: Optional[str] = Field(default=None, max_length=500)


class MoveBody(BaseModel):
    direction: Literal["up", "down"]


def _playlists():
    import user_playlists

    if "user_manager" not in user_playlists._DEPS:
        user_playlists.init(user_manager=get_user_manager())
    return user_playlists


def _playlist_out(row: dict) -> dict:
    out = {k: row.get(k) for k in (
        "id", "name", "track_count", "follower_count", "created_at", "updated_at",
    )}
    out["is_public"] = bool(row.get("is_public"))
    out["share_link"] = (
        _playlists().share_link(config.BOT_USERNAME, row)
        if row.get("is_public") and config.BOT_USERNAME else None
    )
    return out


def _visible_playlist(playlist_id: int, user: dict) -> dict:
    row = get_db().get_playlist(playlist_id)
    if not row or not (str(row["owner_id"]) == str(user["id"]) or row["is_public"]):
        raise HTTPException(404, "Playlist not found")
    return row


def _own_playlist(playlist_id: int, user: dict) -> dict:
    row = _visible_playlist(playlist_id, user)
    if str(row["owner_id"]) != str(user["id"]):
        raise HTTPException(404, "Playlist not found")
    return row


@app.get("/playlists")
async def list_playlists(user=Depends(get_current_user)):
    _touch(user)
    db = get_db()
    max_lists, max_tracks = _playlists().limits(user["id"])
    return {
        "own": [_playlist_out(p) for p in db.list_playlists(user["id"])],
        "followed": [_playlist_out(p) for p in db.list_followed_playlists(user["id"])],
        "limits": {"playlists": max_lists, "tracks": max_tracks},
    }


@app.post("/playlists")
async def create_playlist(body: PlaylistBody, user=Depends(get_current_user)):
    _touch(user)
    playlist, err = _playlists()._create(user["id"], body.name)
    if err == "upl_limit_playlists":
        raise HTTPException(409, "Playlist limit reached")
    if err:
        raise HTTPException(422, "Invalid name")
    return _playlist_out(playlist)


@app.get("/playlists/{playlist_id}")
async def get_playlist(playlist_id: int, user=Depends(get_current_user)):
    _touch(user)
    db = get_db()
    row = _visible_playlist(playlist_id, user)
    out = _playlist_out(row)
    out["is_owner"] = str(row["owner_id"]) == str(user["id"])
    out["following"] = (
        not out["is_owner"] and db.is_following_playlist(user["id"], playlist_id)
    )
    out["items"] = [
        {k: i.get(k) for k in ("id", "title", "artist", "album", "content_key", "position")}
        for i in db.list_playlist_items(playlist_id)
    ]
    return out


@app.patch("/playlists/{playlist_id}")
async def update_playlist(playlist_id: int, body: PlaylistPatch, user=Depends(get_current_user)):
    _touch(user)
    db = get_db()
    _own_playlist(playlist_id, user)
    if body.name is not None:
        name = _playlists()._clean_name(body.name)
        if not name:
            raise HTTPException(422, "Invalid name")
        db.rename_playlist(playlist_id, name)
    if body.is_public is not None:
        db.set_playlist_public(playlist_id, body.is_public)
    return _playlist_out(db.get_playlist(playlist_id))


@app.delete("/playlists/{playlist_id}")
async def delete_playlist(playlist_id: int, user=Depends(get_current_user)):
    _touch(user)
    _own_playlist(playlist_id, user)
    get_db().delete_playlist(playlist_id)
    return {"ok": True}


@app.post("/playlists/{playlist_id}/items")
async def add_playlist_item(
    playlist_id: int, body: PlaylistItemBody, user=Depends(get_current_user),
):
    from cache_manager import content_key

    _touch(user)
    _own_playlist(playlist_id, user)
    _, max_tracks = _playlists().limits(user["id"])
    status = get_db().add_playlist_item(
        playlist_id, body.title.strip(), body.artist, body.album,
        content_key(body.title, body.artist or "", ""), max_tracks,
    )
    if status == "full":
        raise HTTPException(409, "Playlist is full")
    return {"ok": True, "status": status}


def _own_item(playlist_id: int, item_id: int, user: dict) -> dict:
    _own_playlist(playlist_id, user)
    item = get_db().get_playlist_item(item_id)
    if not item or int(item["playlist_id"]) != int(playlist_id):
        raise HTTPException(404, "Track not found")
    return item


@app.delete("/playlists/{playlist_id}/items/{item_id}")
async def remove_playlist_item(playlist_id: int, item_id: int, user=Depends(get_current_user)):
    _touch(user)
    _own_item(playlist_id, item_id, user)
    get_db().remove_playlist_item(item_id)
    return {"ok": True}


@app.post("/playlists/{playlist_id}/items/{item_id}/move")
async def move_playlist_item(
    playlist_id: int, item_id: int, body: MoveBody, user=Depends(get_current_user),
):
    _touch(user)
    _own_item(playlist_id, item_id, user)
    moved = get_db().move_playlist_item(item_id, -1 if body.direction == "up" else 1)
    return {"ok": True, "moved": moved}


@app.post("/playlists/{playlist_id}/follow")
async def follow_playlist(playlist_id: int, user=Depends(get_current_user)):
    _touch(user)
    row = _visible_playlist(playlist_id, user)
    if str(row["owner_id"]) == str(user["id"]):
        raise HTTPException(400, "You own this playlist")
    get_db().follow_playlist(user["id"], playlist_id)
    return {"ok": True}


@app.delete("/playlists/{playlist_id}/follow")
async def unfollow_playlist(playlist_id: int, user=Depends(get_current_user)):
    _touch(user)
    get_db().unfollow_playlist(user["id"], playlist_id)
    return {"ok": True}


@app.get("/top")
async def top(
    period: str = "week",
    kind: Literal["songs", "artists"] = "songs",
    limit: int = Query(default=20, ge=1),
    user=Depends(get_current_user),
):
    import charts

    _touch(user)
    if period not in charts.PERIODS:
        period = "week"
    rows = charts.get_chart(get_db(), kind, period, limit=min(limit, 50))
    items = [
        {k: r.get(k) for k in (
            "rank", "title", "artist", "cnt", "previous_rank",
            "movement", "delta", "peak", "weeks",
        )}
        for r in rows
    ]
    return {"period": period, "kind": kind, "items": items}


@app.post("/discover")
async def discover(user=Depends(get_current_user)):
    import llm_service

    _touch(user)
    if not llm_service.is_configured():
        raise HTTPException(503, "Discover is not configured")
    history = get_user_manager().get_user_history(user["id"], limit=40)
    try:
        recs, _usage = await llm_service.recommend_songs(history, user_id=user["id"])
    except Exception as e:
        logger.exception("discover failed")
        raise HTTPException(500, "Discover failed") from e
    if not recs:
        raise HTTPException(502, "No recommendations")
    return {"items": recs}


@app.get("/files/{token}")
async def serve_file(token: str):
    claims = auth.decode_file_token(token)
    if not claims.get("uid"):
        raise HTTPException(401, "Invalid file token")
    path = claims.get("path")
    if not path or not os.path.isfile(path) or not _allowed_file_path(path):
        raise HTTPException(404, "File not found")
    filename = os.path.basename(path)
    media = "audio/mpeg" if path.endswith(".mp3") else "application/octet-stream"
    return FileResponse(path, media_type=media, filename=filename)


@app.get("/premium/catalog")
async def premium_catalog(user=Depends(get_current_user)):
    import payments

    _touch(user)
    return {
        "products": payments.product_catalog(),
        "bot_username": config.BOT_USERNAME,
        "checkout_deep_link": f"https://t.me/{config.BOT_USERNAME}?start=premium",
        "mini_app_pay": f"https://t.me/{config.BOT_USERNAME}/{os.getenv('WEBAPP_SHORT_NAME', 'app')}?startapp=pay",
    }


@app.post("/premium/invoice")
async def premium_invoice(body: InvoiceBody, user=Depends(get_current_user)):
    """Create Stars invoice link for Mini App openInvoice."""
    import payments
    from telegram import LabeledPrice
    import json

    _touch(user)
    bot = get_bot()
    if not bot:
        raise HTTPException(503, "Bot not configured")

    meta = payments._PRODUCTS.get(body.kind)
    if not meta:
        raise HTTPException(400, "Unknown product")

    # Outside Mini App, client should use deep link instead
    payload = json.dumps({"uid": str(user["id"]), **meta["payload"]}, separators=(",", ":"))
    try:
        link = await bot.create_invoice_link(
            title=meta["title"],
            description=meta["description"],
            payload=payload,
            provider_token="",
            currency="XTR",
            prices=[LabeledPrice(label=meta["title"], amount=meta["stars"])],
        )
    except Exception as e:
        logger.exception("create_invoice_link failed")
        raise HTTPException(500, "Invoice failed") from e
    return {"invoice_url": link, "kind": body.kind, "stars": meta["stars"]}


@app.get("/invite")
async def invite(user=Depends(get_current_user)):
    import referrals

    _touch(user)
    db = get_db()
    credited = db.count_credited_referrals(user["id"]) if hasattr(db, "count_credited_referrals") else 0
    return {
        "link": referrals.invite_link(user["id"]),
        "credited": credited,
        "per_topup": referrals.REFERRALS_PER_TOPUP,
        "topup_amount": __import__("entitlements").TOPUP_AMOUNT,
    }


# --- Admin ---


@app.get("/admin/stats")
async def admin_stats(_admin=Depends(require_admin)):
    users, downloads = get_user_manager().get_stats()
    return {"users": users, "downloads": downloads}


@app.get("/admin/users")
async def admin_users(limit: int = Query(default=50, ge=1), _admin=Depends(require_admin)):
    db = get_db()
    with db._conn() as conn:
        rows = conn.execute(
            "SELECT user_id, username, first_name, total_downloads, last_seen "
            "FROM users ORDER BY last_seen DESC LIMIT ?",
            (min(limit, 200),),
        ).fetchall()
    return {
        "items": [
            {
                "user_id": r[0],
                "username": r[1],
                "first_name": r[2],
                "total_downloads": r[3],
                "last_seen": r[4],
            }
            for r in rows
        ]
    }


@app.post("/admin/grant")
async def admin_grant(body: AdminGrantBody, admin=Depends(require_admin)):
    import payments
    import admin_wizard

    sub = payments.apply_manual_grant(
        get_db(), body.user_id, body.tier, body.days, admin_id=admin["id"]
    )
    notified = False
    bot = get_bot()
    if bot:
        notified = await admin_wizard.notify_user_grant(
            bot, body.user_id, body.tier, sub["expires_at"], body.days,
            user_manager=get_user_manager(),
        )
    return {"ok": True, "subscription": sub, "notified": notified}


@app.post("/admin/topup")
async def admin_topup(body: AdminTopupBody, admin=Depends(require_admin)):
    import payments
    import admin_wizard

    amount, day = payments.apply_manual_topup(
        get_db(), body.user_id, amount=body.amount, admin_id=admin["id"]
    )
    notified = False
    bot = get_bot()
    if bot:
        notified = await admin_wizard.notify_user_topup(
            bot, body.user_id, amount, day, user_manager=get_user_manager(),
        )
    return {"ok": True, "amount": amount, "day": day, "notified": notified}


@app.post("/admin/broadcast")
async def admin_broadcast(body: AdminBroadcastBody, admin=Depends(require_admin)):
    bot = get_bot()
    if not bot:
        raise HTTPException(503, "Bot not configured")
    ids = get_user_manager().get_all_user_ids()
    sent = 0
    failed = 0
    for uid in ids:
        try:
            try:
                await bot.send_message(chat_id=int(uid), text=body.message)
            except RetryAfter as e:
                wait = e.retry_after
                await asyncio.sleep(getattr(wait, "total_seconds", lambda: wait)())
                await bot.send_message(chat_id=int(uid), text=body.message)
            sent += 1
        except Exception:
            failed += 1
        await asyncio.sleep(0.05)
    return {"ok": True, "sent": sent, "failed": failed, "total": len(ids)}


@app.post("/admin/cookies")
async def admin_cookies(file: UploadFile = File(...), _admin=Depends(require_admin)):
    dest = os.getenv("YTDLP_COOKIES", "").strip() or str(
        __import__("pathlib").Path(config.DATABASE_PATH).resolve().parent / "cookies.txt"
    )
    content = await file.read(_COOKIE_UPLOAD_MAX_BYTES + 1)
    if len(content) > _COOKIE_UPLOAD_MAX_BYTES:
        raise HTTPException(413, "Cookie file is too large")
    filtered = filter_cookie_jar(content.decode("utf-8", errors="replace"))
    ok, detail = cookie_jar_status(filtered)
    if not ok:
        raise HTTPException(400, f"Cookie file rejected: {detail}")
    write_private_file(dest, filtered)
    invalidate_youtube_auth_probe()
    return {"ok": True, "path": dest, "bytes": len(filtered.encode("utf-8"))}


@app.get("/admin/creds")
async def admin_creds(_admin=Depends(require_admin)):
    try:
        from cred_status import get_credentials_status

        text, ok = get_credentials_status()
        return {"ok": ok, "status": text}
    except Exception:
        logger.exception("credential status failed")
        return {"ok": False, "status": "Credential status failed"}


@app.get("/admin/export")
async def admin_export(_admin=Depends(require_admin)):
    import csv
    import io

    db = get_db()
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["user_id", "username", "first_name", "total_downloads", "last_seen"])
    with db._conn() as conn:
        for r in conn.execute(
            "SELECT user_id, username, first_name, total_downloads, last_seen FROM users"
        ):
            writer.writerow(r)
    from fastapi.responses import Response

    return Response(
        content=buf.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=users.csv"},
    )


# --- External support agent (shared secret, not Telegram admin JWT) ---


@app.get("/admin/agent/reports")
async def agent_list_reports(
    since: Optional[float] = None,
    limit: int = Query(default=20, ge=1, le=100),
    kind: Optional[str] = None,
    _auth=Depends(require_agent_secret),
):
    """Submitted error reports, newest first, for an external support agent."""
    import error_report

    db = get_db()
    rows = db.list_submitted_error_reports(since=since, limit=limit, kind=kind)
    return {"items": [error_report.report_event_payload(db, row) for row in rows]}


@app.post("/admin/agent/reports/{report_id}/reply")
async def agent_reply_report(
    report_id: int,
    body: AgentReplyBody,
    _auth=Depends(require_agent_secret),
):
    """Reply to the user who submitted this report, via the support thread."""
    import support_chat

    text = body.message.strip()
    if not text or len(text) > 3500:
        raise HTTPException(422, "message is required")

    status, info = await support_chat.reply_to_report(
        get_bot(), get_db(), report_id, text,
    )
    if status == "ok":
        return {
            "ok": True,
            "thread_id": info["thread_id"],
            "user_id": info["user_id"],
        }
    if status == "not_found":
        raise HTTPException(404, "report_not_found")
    if status == "blocked":
        raise HTTPException(403, "forbidden")
    if status == "no_bot":
        raise HTTPException(503, "Bot not configured")
    if status == "empty":
        raise HTTPException(422, "message is required")
    raise HTTPException(502, "send_failed")
