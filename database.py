"""SQLite persistence for users, history, cache, and analytics."""

import json
import os
import sqlite3
import time
from contextlib import contextmanager

DEFAULT_DB_PATH = os.getenv("DATABASE_PATH", "hiit_radio.db")

# Seconds between personal mixes, per user setting.
MIX_INTERVALS = {"daily": 86400, "weekly": 7 * 86400}

_SCHEMA = """
PRAGMA journal_mode=WAL;

CREATE TABLE IF NOT EXISTS users (
    user_id TEXT PRIMARY KEY,
    username TEXT,
    first_name TEXT,
    last_seen REAL,
    first_seen REAL,
    total_downloads INTEGER DEFAULT 0,
    is_blocked INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS rate_limit_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    created_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_rate_limit_user_time
    ON rate_limit_events(user_id, created_at);

CREATE TABLE IF NOT EXISTS download_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    title TEXT,
    artist TEXT,
    album TEXT,
    platform TEXT,
    source_url TEXT,
    file_hash TEXT,
    cached INTEGER DEFAULT 0,
    created_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_history_user_time
    ON download_history(user_id, created_at DESC);

CREATE INDEX IF NOT EXISTS idx_history_time
    ON download_history(created_at);

CREATE TABLE IF NOT EXISTS cache_files (
    content_key TEXT PRIMARY KEY,
    path TEXT NOT NULL,
    size_bytes INTEGER DEFAULT 0,
    expires_at REAL NOT NULL,
    hit_count INTEGER DEFAULT 0,
    title TEXT,
    artist TEXT,
    created_at REAL NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_cache_expires ON cache_files(expires_at);

CREATE TABLE IF NOT EXISTS analytics_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_type TEXT NOT NULL,
    user_id TEXT,
    payload_json TEXT,
    created_at REAL NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_analytics_type_time
    ON analytics_events(event_type, created_at DESC);

CREATE TABLE IF NOT EXISTS user_artist_stats (
    user_id TEXT NOT NULL,
    artist TEXT NOT NULL,
    download_count INTEGER DEFAULT 0,
    PRIMARY KEY (user_id, artist)
);

CREATE TABLE IF NOT EXISTS broadcast_pending (
    token TEXT PRIMARY KEY,
    message TEXT NOT NULL,
    created_at REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS user_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    request_type TEXT NOT NULL,
    text TEXT,
    created_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_user_requests_user_time
    ON user_requests(user_id, created_at DESC);

CREATE INDEX IF NOT EXISTS idx_user_requests_time
    ON user_requests(created_at DESC);

CREATE TABLE IF NOT EXISTS llm_usage (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    model TEXT,
    prompt_tokens INTEGER DEFAULT 0,
    completion_tokens INTEGER DEFAULT 0,
    total_tokens INTEGER DEFAULT 0,
    cached INTEGER DEFAULT 0,
    success INTEGER DEFAULT 1,
    recommendations_count INTEGER DEFAULT 0,
    created_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_llm_usage_user_time
    ON llm_usage(user_id, created_at DESC);

CREATE TABLE IF NOT EXISTS favorites (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    title TEXT NOT NULL,
    artist TEXT,
    album TEXT,
    content_key TEXT NOT NULL,
    created_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    UNIQUE(user_id, content_key)
);

CREATE INDEX IF NOT EXISTS idx_favorites_user_time
    ON favorites(user_id, created_at DESC);

CREATE TABLE IF NOT EXISTS release_feed (
    album_id TEXT PRIMARY KEY,
    artist_id TEXT NOT NULL,
    artist_name TEXT NOT NULL,
    title TEXT NOT NULL,
    release_date TEXT NOT NULL,
    record_type TEXT,
    link TEXT NOT NULL,
    refreshed_at REAL NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_release_feed_date
    ON release_feed(release_date DESC);

CREATE INDEX IF NOT EXISTS idx_favorites_key
    ON favorites(content_key);

CREATE TABLE IF NOT EXISTS playlists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    owner_id TEXT NOT NULL,
    name TEXT NOT NULL,
    is_public INTEGER NOT NULL DEFAULT 0,
    share_token TEXT NOT NULL UNIQUE,
    created_at REAL NOT NULL,
    updated_at REAL NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_playlists_owner
    ON playlists(owner_id, created_at);

CREATE TABLE IF NOT EXISTS playlist_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    playlist_id INTEGER NOT NULL,
    position INTEGER NOT NULL,
    title TEXT NOT NULL,
    artist TEXT,
    album TEXT,
    content_key TEXT NOT NULL,
    added_at REAL NOT NULL,
    FOREIGN KEY (playlist_id) REFERENCES playlists(id),
    UNIQUE(playlist_id, content_key)
);

CREATE INDEX IF NOT EXISTS idx_playlist_items_order
    ON playlist_items(playlist_id, position);

CREATE TABLE IF NOT EXISTS playlist_follows (
    user_id TEXT NOT NULL,
    playlist_id INTEGER NOT NULL,
    created_at REAL NOT NULL,
    PRIMARY KEY (user_id, playlist_id)
);

CREATE TABLE IF NOT EXISTS subscriptions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    tier TEXT NOT NULL,
    starts_at REAL NOT NULL,
    expires_at REAL NOT NULL,
    source TEXT,
    created_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_subscriptions_user_expires
    ON subscriptions(user_id, expires_at DESC);

CREATE TABLE IF NOT EXISTS quota_bonuses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    day TEXT NOT NULL,
    amount INTEGER NOT NULL,
    source TEXT,
    created_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_quota_bonuses_user_day
    ON quota_bonuses(user_id, day);

CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    provider TEXT NOT NULL,
    kind TEXT NOT NULL,
    amount INTEGER DEFAULT 0,
    currency TEXT,
    telegram_charge_id TEXT,
    status TEXT NOT NULL,
    created_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    UNIQUE(telegram_charge_id)
);

CREATE INDEX IF NOT EXISTS idx_payments_user_time
    ON payments(user_id, created_at DESC);

CREATE TABLE IF NOT EXISTS referrals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    inviter_id TEXT NOT NULL,
    invited_id TEXT NOT NULL,
    credited INTEGER DEFAULT 0,
    created_at REAL NOT NULL,
    FOREIGN KEY (inviter_id) REFERENCES users(user_id),
    FOREIGN KEY (invited_id) REFERENCES users(user_id),
    UNIQUE(invited_id)
);

CREATE INDEX IF NOT EXISTS idx_referrals_inviter
    ON referrals(inviter_id, credited);

CREATE TABLE IF NOT EXISTS gift_codes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT NOT NULL UNIQUE,
    buyer_id TEXT NOT NULL,
    tier TEXT NOT NULL,
    days INTEGER NOT NULL,
    created_at REAL NOT NULL,
    redeemed_by TEXT,
    redeemed_at REAL,
    subscription_id INTEGER,
    revoked_at REAL
);

CREATE TABLE IF NOT EXISTS weekly_mix_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    title TEXT NOT NULL,
    artist TEXT,
    created_at REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS mix_feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    item_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    artist TEXT,
    rating INTEGER NOT NULL,
    created_at REAL NOT NULL,
    UNIQUE(user_id, item_id)
);

CREATE TABLE IF NOT EXISTS followed_artists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    artist_name TEXT NOT NULL,
    deezer_artist_id TEXT NOT NULL,
    artist_image_url TEXT,
    created_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    UNIQUE(user_id, deezer_artist_id)
);

CREATE INDEX IF NOT EXISTS idx_followed_artists_user
    ON followed_artists(user_id);

CREATE INDEX IF NOT EXISTS idx_followed_artists_deezer
    ON followed_artists(deezer_artist_id);

CREATE TABLE IF NOT EXISTS artist_releases (
    deezer_artist_id TEXT NOT NULL,
    deezer_album_id TEXT NOT NULL,
    title TEXT NOT NULL,
    release_date TEXT,
    notified_at REAL NOT NULL,
    PRIMARY KEY (deezer_artist_id, deezer_album_id)
);

CREATE TABLE IF NOT EXISTS user_error_reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    username TEXT,
    first_name TEXT,
    error_kind TEXT NOT NULL,
    error_code TEXT,
    user_message TEXT,
    context_json TEXT,
    created_at REAL NOT NULL,
    submitted_at REAL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_user_error_reports_submitted
    ON user_error_reports(submitted_at DESC);

CREATE INDEX IF NOT EXISTS idx_user_error_reports_user_time
    ON user_error_reports(user_id, created_at DESC);

CREATE TABLE IF NOT EXISTS support_threads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    report_id INTEGER NOT NULL,
    user_id TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'open',
    opened_at REAL NOT NULL,
    closed_at REAL,
    FOREIGN KEY (report_id) REFERENCES user_error_reports(id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_support_threads_user_status
    ON support_threads(user_id, status);

CREATE TABLE IF NOT EXISTS support_admin_sessions (
    admin_id TEXT PRIMARY KEY,
    thread_id INTEGER NOT NULL,
    updated_at REAL NOT NULL,
    FOREIGN KEY (thread_id) REFERENCES support_threads(id)
);

CREATE TABLE IF NOT EXISTS support_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    thread_id INTEGER NOT NULL,
    from_role TEXT NOT NULL,
    text TEXT NOT NULL,
    created_at REAL NOT NULL,
    FOREIGN KEY (thread_id) REFERENCES support_threads(id)
);

CREATE INDEX IF NOT EXISTS idx_support_messages_thread
    ON support_messages(thread_id, created_at);

CREATE TABLE IF NOT EXISTS user_music_submissions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    title TEXT NOT NULL,
    artist TEXT NOT NULL,
    genre TEXT,
    audio_path TEXT NOT NULL,
    artwork_path TEXT,
    telegram_audio_file_id TEXT,
    admin_id TEXT,
    reviewed_at REAL,
    reject_reason TEXT,
    quota_bonus_granted INTEGER DEFAULT 0,
    created_at REAL NOT NULL,
    updated_at REAL NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE INDEX IF NOT EXISTS idx_user_music_submissions_user
    ON user_music_submissions(user_id, created_at DESC);

CREATE INDEX IF NOT EXISTS idx_user_music_submissions_status
    ON user_music_submissions(status, created_at DESC);

CREATE INDEX IF NOT EXISTS idx_user_music_submissions_approved
    ON user_music_submissions(status, title, artist);

CREATE TABLE IF NOT EXISTS changelog_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    notes TEXT NOT NULL,
    source TEXT NOT NULL DEFAULT 'pending',
    status TEXT NOT NULL DEFAULT 'skipped',
    skipped_langs TEXT,
    created_at REAL NOT NULL,
    updated_at REAL NOT NULL,
    broadcast_at REAL
);

CREATE INDEX IF NOT EXISTS idx_changelog_entries_status
    ON changelog_entries(status, created_at DESC);
"""

EXPORT_EVENT_LIMIT = 10000


class Database:
    def __init__(self, db_path=None):
        self.db_path = db_path or DEFAULT_DB_PATH
        self._init_schema()

    @contextmanager
    def _conn(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_schema(self):
        with self._conn() as conn:
            conn.executescript(_SCHEMA)
            try:
                conn.execute(
                    "ALTER TABLE cache_files ADD COLUMN telegram_file_id TEXT"
                )
            except sqlite3.OperationalError:
                pass
            try:
                conn.execute(
                    "ALTER TABLE users ADD COLUMN audio_quality TEXT DEFAULT '256'"
                )
            except sqlite3.OperationalError:
                pass
            try:
                conn.execute(
                    "ALTER TABLE users ADD COLUMN language TEXT"
                )
            except sqlite3.OperationalError:
                pass
            for statement in (
                "ALTER TABLE users ADD COLUMN commands_lang TEXT",
                "ALTER TABLE users ADD COLUMN weekly_mix_enabled INTEGER DEFAULT 0",
                "ALTER TABLE users ADD COLUMN weekly_mix_last_sent REAL",
                "ALTER TABLE users ADD COLUMN mix_frequency TEXT DEFAULT 'weekly'",
                "ALTER TABLE payments ADD COLUMN grant_type TEXT",
                "ALTER TABLE payments ADD COLUMN grant_ref INTEGER",
                "ALTER TABLE payments ADD COLUMN grant_days INTEGER",
                "ALTER TABLE payments ADD COLUMN refunded_at REAL",
                "ALTER TABLE followed_artists ADD COLUMN alerts_muted INTEGER DEFAULT 0",
            ):
                try:
                    conn.execute(statement)
                except sqlite3.OperationalError:
                    pass

    # --- Users ---

    def touch_user(self, user_id, username=None, first_name=None):
        user_id = str(user_id)
        now = time.time()
        with self._conn() as conn:
            row = conn.execute(
                "SELECT user_id FROM users WHERE user_id = ?", (user_id,)
            ).fetchone()
            if row:
                conn.execute(
                    """UPDATE users SET username=COALESCE(?, username),
                       first_name=COALESCE(?, first_name), last_seen=? WHERE user_id=?""",
                    (username, first_name, now, user_id),
                )
            else:
                conn.execute(
                    """INSERT INTO users (user_id, username, first_name, first_seen, last_seen)
                       VALUES (?, ?, ?, ?, ?)""",
                    (user_id, username, first_name, now, now),
                )

    def get_audio_quality(self, user_id, default="256"):
        user_id = str(user_id)
        with self._conn() as conn:
            row = conn.execute(
                "SELECT audio_quality FROM users WHERE user_id = ?", (user_id,)
            ).fetchone()
        if not row or not row["audio_quality"]:
            return default
        return row["audio_quality"]

    def set_audio_quality(self, user_id, quality):
        user_id = str(user_id)
        self.touch_user(user_id)
        with self._conn() as conn:
            conn.execute(
                "UPDATE users SET audio_quality = ? WHERE user_id = ?",
                (quality, user_id),
            )

    def get_language(self, user_id):
        user_id = str(user_id)
        with self._conn() as conn:
            row = conn.execute(
                "SELECT language FROM users WHERE user_id = ?", (user_id,)
            ).fetchone()
        if not row:
            return None
        try:
            return row["language"]
        except (KeyError, IndexError, TypeError):
            return None

    def set_language(self, user_id, language):
        user_id = str(user_id)
        self.touch_user(user_id)
        with self._conn() as conn:
            conn.execute(
                "UPDATE users SET language = ? WHERE user_id = ?",
                (language, user_id),
            )

    def get_commands_lang(self, user_id):
        """Language of the last per-user Telegram command menu we registered."""
        user_id = str(user_id)
        with self._conn() as conn:
            row = conn.execute(
                "SELECT commands_lang FROM users WHERE user_id = ?", (user_id,)
            ).fetchone()
        if not row:
            return None
        try:
            return row["commands_lang"]
        except (KeyError, IndexError, TypeError):
            return None

    def set_commands_lang(self, user_id, language):
        user_id = str(user_id)
        self.touch_user(user_id)
        with self._conn() as conn:
            conn.execute(
                "UPDATE users SET commands_lang = ? WHERE user_id = ?",
                (language, user_id),
            )

    def list_users_needing_commands_sync(self, limit=500):
        """Users with a stored language whose Telegram command menu is stale."""
        limit = max(1, min(int(limit), 5000))
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT user_id, language FROM users
                   WHERE language IS NOT NULL AND TRIM(language) != ''
                     AND (commands_lang IS NULL OR commands_lang != language)
                   ORDER BY last_seen DESC
                   LIMIT ?""",
                (limit,),
            ).fetchall()
        return [dict(r) for r in rows]

    def count_users_needing_commands_sync(self):
        with self._conn() as conn:
            return conn.execute(
                """SELECT COUNT(*) AS c FROM users
                   WHERE language IS NOT NULL AND TRIM(language) != ''
                     AND (commands_lang IS NULL OR commands_lang != language)"""
            ).fetchone()["c"]

    def count_submitted_error_reports(self):
        with self._conn() as conn:
            return conn.execute(
                "SELECT COUNT(*) AS c FROM user_error_reports WHERE submitted_at IS NOT NULL"
            ).fetchone()["c"]

    def get_all_user_ids(self):
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT user_id FROM users WHERE is_blocked = 0"
            ).fetchall()
            return [r["user_id"] for r in rows]

    def get_stats(self):
        with self._conn() as conn:
            users = conn.execute("SELECT COUNT(*) AS c FROM users").fetchone()["c"]
            downloads = conn.execute(
                "SELECT COALESCE(SUM(total_downloads), 0) AS c FROM users"
            ).fetchone()["c"]
            return users, downloads

    # --- Rate limiting ---

    def check_rate_limit(self, user_id, limit=10, period=3600):
        """Legacy rolling-window check (kept for compatibility). Prunes only very
        old rows so calendar-day quota counting still works."""
        user_id = str(user_id)
        now = time.time()
        # Keep at least 3 days of events for daily quota accounting.
        prune_before = now - max(period, 3 * 86400)
        with self._conn() as conn:
            conn.execute(
                "DELETE FROM rate_limit_events WHERE user_id=? AND created_at < ?",
                (user_id, prune_before),
            )
            count = conn.execute(
                """SELECT COUNT(*) AS c FROM rate_limit_events
                   WHERE user_id=? AND created_at >= ?""",
                (user_id, now - period),
            ).fetchone()["c"]
            if count >= limit:
                oldest = conn.execute(
                    """SELECT MIN(created_at) AS t FROM rate_limit_events
                       WHERE user_id=? AND created_at >= ?""",
                    (user_id, now - period),
                ).fetchone()["t"]
                wait = int(period - (now - oldest)) if oldest else period
                return False, max(wait, 0)
        return True, 0

    def count_rate_events_between(self, user_id, start_ts, end_ts=None):
        user_id = str(user_id)
        end_ts = end_ts if end_ts is not None else time.time()
        with self._conn() as conn:
            return conn.execute(
                """SELECT COUNT(*) AS c FROM rate_limit_events
                   WHERE user_id=? AND created_at >= ? AND created_at < ?""",
                (user_id, float(start_ts), float(end_ts)),
            ).fetchone()["c"]

    def prune_rate_events_older_than(self, older_than_ts):
        with self._conn() as conn:
            cur = conn.execute(
                "DELETE FROM rate_limit_events WHERE created_at < ?",
                (float(older_than_ts),),
            )
            return cur.rowcount

    def record_rate_event(self, user_id):
        user_id = str(user_id)
        with self._conn() as conn:
            conn.execute(
                "INSERT INTO rate_limit_events (user_id, created_at) VALUES (?, ?)",
                (user_id, time.time()),
            )
            conn.execute(
                "UPDATE users SET total_downloads = total_downloads + 1, last_seen = ? WHERE user_id = ?",
                (time.time(), user_id),
            )

    # --- Download history ---

    def log_download(self, user_id, title, artist, platform, source_url=None,
                     album=None, file_hash=None, cached=False):
        user_id = str(user_id)
        now = time.time()
        with self._conn() as conn:
            cur = conn.execute(
                """INSERT INTO download_history
                   (user_id, title, artist, album, platform, source_url, file_hash, cached, created_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (user_id, title, artist, album, platform, source_url, file_hash,
                 1 if cached else 0, now),
            )
            if artist:
                conn.execute(
                    """INSERT INTO user_artist_stats (user_id, artist, download_count)
                       VALUES (?, ?, 1)
                       ON CONFLICT(user_id, artist) DO UPDATE SET
                       download_count = download_count + 1""",
                    (user_id, artist),
                )
            return cur.lastrowid

    def get_user_history(self, user_id, limit=10, since=None):
        user_id = str(user_id)
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT id, title, artist, album, platform, created_at
                   FROM download_history WHERE user_id=? AND created_at>=?
                   ORDER BY created_at DESC LIMIT ?""",
                (user_id, float(since or 0), limit),
            ).fetchall()
            return [dict(r) for r in rows]

    def get_history_by_id(self, history_id, user_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM download_history WHERE id=? AND user_id=?",
                (history_id, str(user_id)),
            ).fetchone()
            return dict(row) if row else None

    # --- Favorites ---

    def add_favorite(self, user_id, title, artist=None, album=None, content_key=None):
        user_id = str(user_id)
        title = (title or "").strip()
        if not title or not content_key:
            return None
        now = time.time()
        with self._conn() as conn:
            conn.execute(
                """INSERT INTO favorites (user_id, title, artist, album, content_key, created_at)
                   VALUES (?, ?, ?, ?, ?, ?)
                   ON CONFLICT(user_id, content_key) DO UPDATE SET
                     title=excluded.title,
                     artist=excluded.artist,
                     album=excluded.album,
                     created_at=excluded.created_at""",
                (user_id, title, artist, album, content_key, now),
            )
            row = conn.execute(
                "SELECT id FROM favorites WHERE user_id=? AND content_key=?",
                (user_id, content_key),
            ).fetchone()
            return row["id"] if row else None

    def remove_favorite(self, user_id, content_key):
        user_id = str(user_id)
        with self._conn() as conn:
            cur = conn.execute(
                "DELETE FROM favorites WHERE user_id=? AND content_key=?",
                (user_id, content_key),
            )
            return cur.rowcount > 0

    def is_favorite(self, user_id, content_key):
        user_id = str(user_id)
        with self._conn() as conn:
            row = conn.execute(
                "SELECT 1 FROM favorites WHERE user_id=? AND content_key=? LIMIT 1",
                (user_id, content_key),
            ).fetchone()
            return bool(row)

    def list_favorites(self, user_id, limit=30):
        user_id = str(user_id)
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT id, title, artist, album, content_key, created_at
                   FROM favorites WHERE user_id=?
                   ORDER BY created_at DESC LIMIT ?""",
                (user_id, limit),
            ).fetchall()
            return [dict(r) for r in rows]

    def get_favorite_by_id(self, favorite_id, user_id=None):
        with self._conn() as conn:
            if user_id is not None:
                row = conn.execute(
                    "SELECT * FROM favorites WHERE id=? AND user_id=?",
                    (favorite_id, str(user_id)),
                ).fetchone()
            else:
                row = conn.execute(
                    "SELECT * FROM favorites WHERE id=?", (favorite_id,)
                ).fetchone()
            return dict(row) if row else None

    def track_social_counts(self, content_key, title, artist):
        """(users who favorited, total downloads) for one track."""
        with self._conn() as conn:
            likes = conn.execute(
                "SELECT COUNT(*) AS c FROM favorites WHERE content_key=?", (content_key,)
            ).fetchone()["c"]
            downloads = conn.execute(
                """SELECT COUNT(*) AS c FROM download_history
                   WHERE LOWER(TRIM(title))=? AND LOWER(TRIM(COALESCE(artist, '')))=?""",
                ((title or "").strip().lower(), (artist or "").strip().lower()),
            ).fetchone()["c"]
        return int(likes), int(downloads)

    # --- User playlists ---

    def create_playlist(self, owner_id, name, share_token):
        now = time.time()
        with self._conn() as conn:
            cur = conn.execute(
                """INSERT INTO playlists
                   (owner_id, name, is_public, share_token, created_at, updated_at)
                   VALUES (?, ?, 0, ?, ?, ?)""",
                (str(owner_id), name, share_token, now, now),
            )
            return cur.lastrowid

    def count_playlists(self, owner_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT COUNT(*) AS c FROM playlists WHERE owner_id=?", (str(owner_id),)
            ).fetchone()
            return int(row["c"])

    def list_playlists(self, owner_id):
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT p.*, (SELECT COUNT(*) FROM playlist_items i
                                WHERE i.playlist_id=p.id) AS track_count
                   FROM playlists p WHERE p.owner_id=?
                   ORDER BY p.created_at""",
                (str(owner_id),),
            ).fetchall()
            return [dict(r) for r in rows]

    def list_followed_playlists(self, user_id):
        """Public playlists the user follows (a playlist made private drops out)."""
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT p.*, (SELECT COUNT(*) FROM playlist_items i
                                WHERE i.playlist_id=p.id) AS track_count
                   FROM playlist_follows f JOIN playlists p ON p.id=f.playlist_id
                   WHERE f.user_id=? AND p.is_public=1
                   ORDER BY f.created_at""",
                (str(user_id),),
            ).fetchall()
            return [dict(r) for r in rows]

    def get_playlist(self, playlist_id):
        with self._conn() as conn:
            row = conn.execute(
                """SELECT p.*, (SELECT COUNT(*) FROM playlist_items i
                                WHERE i.playlist_id=p.id) AS track_count,
                          (SELECT COUNT(*) FROM playlist_follows f
                                WHERE f.playlist_id=p.id) AS follower_count
                   FROM playlists p WHERE p.id=?""",
                (int(playlist_id),),
            ).fetchone()
            return dict(row) if row else None

    def get_playlist_by_token(self, share_token):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT id FROM playlists WHERE share_token=?", (share_token,)
            ).fetchone()
        return self.get_playlist(row["id"]) if row else None

    def rename_playlist(self, playlist_id, name):
        with self._conn() as conn:
            cur = conn.execute(
                "UPDATE playlists SET name=?, updated_at=? WHERE id=?",
                (name, time.time(), int(playlist_id)),
            )
            return cur.rowcount > 0

    def set_playlist_public(self, playlist_id, is_public):
        with self._conn() as conn:
            cur = conn.execute(
                "UPDATE playlists SET is_public=?, updated_at=? WHERE id=?",
                (1 if is_public else 0, time.time(), int(playlist_id)),
            )
            return cur.rowcount > 0

    def delete_playlist(self, playlist_id):
        playlist_id = int(playlist_id)
        with self._conn() as conn:
            conn.execute("DELETE FROM playlist_items WHERE playlist_id=?", (playlist_id,))
            conn.execute("DELETE FROM playlist_follows WHERE playlist_id=?", (playlist_id,))
            cur = conn.execute("DELETE FROM playlists WHERE id=?", (playlist_id,))
            return cur.rowcount > 0

    def add_playlist_item(self, playlist_id, title, artist, album, content_key, max_items):
        """Append a track. Returns ``added``, ``exists`` or ``full``."""
        playlist_id = int(playlist_id)
        now = time.time()
        with self._conn() as conn:
            if conn.execute(
                "SELECT 1 FROM playlist_items WHERE playlist_id=? AND content_key=?",
                (playlist_id, content_key),
            ).fetchone():
                return "exists"
            row = conn.execute(
                """SELECT COUNT(*) AS c, COALESCE(MAX(position), -1) AS last
                   FROM playlist_items WHERE playlist_id=?""",
                (playlist_id,),
            ).fetchone()
            if row["c"] >= max_items:
                return "full"
            conn.execute(
                """INSERT INTO playlist_items
                   (playlist_id, position, title, artist, album, content_key, added_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (playlist_id, row["last"] + 1, title, artist, album, content_key, now),
            )
            conn.execute(
                "UPDATE playlists SET updated_at=? WHERE id=?", (now, playlist_id)
            )
            return "added"

    def list_playlist_items(self, playlist_id):
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT * FROM playlist_items WHERE playlist_id=?
                   ORDER BY position, id""",
                (int(playlist_id),),
            ).fetchall()
            return [dict(r) for r in rows]

    def get_playlist_item(self, item_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM playlist_items WHERE id=?", (int(item_id),)
            ).fetchone()
            return dict(row) if row else None

    def remove_playlist_item(self, item_id):
        with self._conn() as conn:
            cur = conn.execute("DELETE FROM playlist_items WHERE id=?", (int(item_id),))
            return cur.rowcount > 0

    def move_playlist_item(self, item_id, delta):
        """Swap a track with its neighbour (``delta`` -1 = up, +1 = down)."""
        with self._conn() as conn:
            item = conn.execute(
                "SELECT id, playlist_id, position FROM playlist_items WHERE id=?",
                (int(item_id),),
            ).fetchone()
            if not item:
                return False
            if delta < 0:
                other = conn.execute(
                    """SELECT id, position FROM playlist_items
                       WHERE playlist_id=? AND (position<? OR (position=? AND id<?))
                       ORDER BY position DESC, id DESC LIMIT 1""",
                    (item["playlist_id"], item["position"], item["position"], item["id"]),
                ).fetchone()
            else:
                other = conn.execute(
                    """SELECT id, position FROM playlist_items
                       WHERE playlist_id=? AND (position>? OR (position=? AND id>?))
                       ORDER BY position, id LIMIT 1""",
                    (item["playlist_id"], item["position"], item["position"], item["id"]),
                ).fetchone()
            if not other:
                return False
            a, b = item["position"], other["position"]
            if a == b:
                b = a + (1 if delta > 0 else -1)
            conn.execute("UPDATE playlist_items SET position=? WHERE id=?", (b, item["id"]))
            conn.execute("UPDATE playlist_items SET position=? WHERE id=?", (a, other["id"]))
            return True

    def follow_playlist(self, user_id, playlist_id):
        with self._conn() as conn:
            conn.execute(
                """INSERT OR IGNORE INTO playlist_follows (user_id, playlist_id, created_at)
                   VALUES (?, ?, ?)""",
                (str(user_id), int(playlist_id), time.time()),
            )

    def unfollow_playlist(self, user_id, playlist_id):
        with self._conn() as conn:
            conn.execute(
                "DELETE FROM playlist_follows WHERE user_id=? AND playlist_id=?",
                (str(user_id), int(playlist_id)),
            )

    def is_following_playlist(self, user_id, playlist_id):
        with self._conn() as conn:
            return bool(conn.execute(
                "SELECT 1 FROM playlist_follows WHERE user_id=? AND playlist_id=?",
                (str(user_id), int(playlist_id)),
            ).fetchone())

    # --- Charts ---

    def get_top_songs(self, period="week", limit=10):
        """Top songs from download_history for day|week|all."""
        now = time.time()
        if period == "day":
            cutoff = now - 86400
        elif period == "all":
            cutoff = 0
        else:
            cutoff = now - 7 * 86400
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT title, artist, COUNT(*) AS cnt
                   FROM download_history
                   WHERE created_at >= ? AND title IS NOT NULL AND TRIM(title) != ''
                   GROUP BY LOWER(TRIM(title)), LOWER(TRIM(COALESCE(artist, '')))
                   ORDER BY cnt DESC, MAX(created_at) DESC
                   LIMIT ?""",
                (cutoff, limit),
            ).fetchall()
            return [dict(r) for r in rows]

    def get_top_artists(self, period="week", limit=10):
        now = time.time()
        if period == "day":
            cutoff = now - 86400
        elif period == "all":
            cutoff = 0
        else:
            cutoff = now - 7 * 86400
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT artist, COUNT(*) AS cnt
                   FROM download_history
                   WHERE created_at >= ?
                     AND artist IS NOT NULL AND TRIM(artist) != ''
                   GROUP BY LOWER(TRIM(artist))
                   ORDER BY cnt DESC, MAX(created_at) DESC
                   LIMIT ?""",
                (cutoff, limit),
            ).fetchall()
            return [dict(r) for r in rows]

    def chart_window(self, kind, start, end, limit=50):
        """Ranked songs or artists downloaded in [start, end), with a stable key."""
        if kind == "artists":
            sql = """SELECT LOWER(TRIM(artist)) AS chart_key, NULL AS title,
                            MAX(artist) AS artist, COUNT(*) AS cnt
                     FROM download_history
                     WHERE created_at >= ? AND created_at < ?
                       AND artist IS NOT NULL AND TRIM(artist) != ''
                     GROUP BY LOWER(TRIM(artist))
                     ORDER BY cnt DESC, MAX(created_at) DESC
                     LIMIT ?"""
        else:
            sql = """SELECT LOWER(TRIM(title)) || '|' || LOWER(TRIM(COALESCE(artist, '')))
                              AS chart_key,
                            MAX(title) AS title, MAX(artist) AS artist, COUNT(*) AS cnt
                     FROM download_history
                     WHERE created_at >= ? AND created_at < ?
                       AND title IS NOT NULL AND TRIM(title) != ''
                     GROUP BY LOWER(TRIM(title)), LOWER(TRIM(COALESCE(artist, '')))
                     ORDER BY cnt DESC, MAX(created_at) DESC
                     LIMIT ?"""
        with self._conn() as conn:
            rows = conn.execute(sql, (start, end, limit)).fetchall()
        return [dict(r, rank=i) for i, r in enumerate(rows, 1)]

    # --- Cache index ---

    def get_cache_entry(self, content_key):
        now = time.time()
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM cache_files WHERE content_key=? AND expires_at > ?",
                (content_key, now),
            ).fetchone()
            if row:
                conn.execute(
                    "UPDATE cache_files SET hit_count = hit_count + 1 WHERE content_key=?",
                    (content_key,),
                )
                return dict(row)
        return None

    def upsert_cache_entry(self, content_key, path, size_bytes, expires_at, title=None, artist=None,
                           telegram_file_id=None):
        now = time.time()
        with self._conn() as conn:
            conn.execute(
                """INSERT INTO cache_files
                   (content_key, path, size_bytes, expires_at, hit_count, title, artist, created_at,
                    telegram_file_id)
                   VALUES (?, ?, ?, ?, 0, ?, ?, ?, ?)
                   ON CONFLICT(content_key) DO UPDATE SET
                   path=excluded.path, size_bytes=excluded.size_bytes,
                   expires_at=excluded.expires_at, title=excluded.title, artist=excluded.artist,
                   telegram_file_id=COALESCE(excluded.telegram_file_id, cache_files.telegram_file_id)""",
                (content_key, path, size_bytes, expires_at, title, artist, now, telegram_file_id),
            )

    def set_cache_file_id(self, content_key, file_id):
        with self._conn() as conn:
            conn.execute(
                "UPDATE cache_files SET telegram_file_id=? WHERE content_key=?",
                (file_id, content_key),
            )

    def get_cache_file_id(self, content_key):
        entry = self.get_cache_entry(content_key)
        if entry:
            return entry.get("telegram_file_id")
        return None

    def delete_cache_entry(self, content_key):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT path FROM cache_files WHERE content_key=?", (content_key,)
            ).fetchone()
            conn.execute("DELETE FROM cache_files WHERE content_key=?", (content_key,))
            return dict(row) if row else None

    def delete_cache_entries_by_title_artist(self, title, artist):
        """Remove all quality/source variants for a title+artist pair."""
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT content_key, path FROM cache_files
                   WHERE lower(coalesce(title, '')) = lower(?)
                     AND lower(coalesce(artist, '')) = lower(?)""",
                ((title or "").strip(), (artist or "").strip()),
            ).fetchall()
            conn.execute(
                """DELETE FROM cache_files
                   WHERE lower(coalesce(title, '')) = lower(?)
                     AND lower(coalesce(artist, '')) = lower(?)""",
                ((title or "").strip(), (artist or "").strip()),
            )
            return [dict(r) for r in rows]

    def delete_all_cache_entries(self):
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT content_key, path FROM cache_files"
            ).fetchall()
            conn.execute("DELETE FROM cache_files")
            return [dict(r) for r in rows]

    def delete_expired_cache_entries(self):
        now = time.time()
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT content_key, path FROM cache_files WHERE expires_at <= ?", (now,)
            ).fetchall()
            conn.execute("DELETE FROM cache_files WHERE expires_at <= ?", (now,))
            return [dict(r) for r in rows]

    # --- Analytics ---

    def log_event(self, event_type, user_id=None, payload=None):
        with self._conn() as conn:
            conn.execute(
                """INSERT INTO analytics_events (event_type, user_id, payload_json, created_at)
                   VALUES (?, ?, ?, ?)""",
                (event_type, str(user_id) if user_id else None,
                 json.dumps(payload or {}), time.time()),
            )

    def top_artists(self, limit=10):
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT artist, COUNT(*) AS cnt FROM download_history
                   WHERE artist IS NOT NULL AND artist != ''
                   GROUP BY artist ORDER BY cnt DESC LIMIT ?""",
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]

    def top_songs(self, limit=10):
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT title, artist, COUNT(*) AS cnt FROM download_history
                   WHERE title IS NOT NULL
                   GROUP BY title, artist ORDER BY cnt DESC LIMIT ?""",
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]

    def platform_breakdown(self):
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT platform, COUNT(*) AS cnt FROM download_history
                   WHERE platform IS NOT NULL GROUP BY platform ORDER BY cnt DESC"""
            ).fetchall()
            return [dict(r) for r in rows]

    def cache_hit_rate(self):
        with self._conn() as conn:
            total = conn.execute("SELECT COUNT(*) AS c FROM download_history").fetchone()["c"]
            cached = conn.execute(
                "SELECT COUNT(*) AS c FROM download_history WHERE cached=1"
            ).fetchone()["c"]
            return cached, total

    def user_top_artists(self, user_id, limit=3):
        user_id = str(user_id)
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT artist, download_count FROM user_artist_stats
                   WHERE user_id=? ORDER BY download_count DESC LIMIT ?""",
                (user_id, limit),
            ).fetchall()
            return [dict(r) for r in rows]

    def global_top_artists(self, limit=3):
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT artist, SUM(download_count) AS download_count
                   FROM user_artist_stats GROUP BY artist
                   ORDER BY download_count DESC LIMIT ?""",
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]

    # --- Broadcast confirmation ---

    def save_broadcast_pending(self, token, message):
        with self._conn() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO broadcast_pending (token, message, created_at) VALUES (?, ?, ?)",
                (token, message, time.time()),
            )

    def pop_broadcast_pending(self, token):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT message FROM broadcast_pending WHERE token=?", (token,)
            ).fetchone()
            conn.execute("DELETE FROM broadcast_pending WHERE token=?", (token,))
            return row["message"] if row else None

    # --- User requests ---

    def log_user_request(self, user_id, request_type, text=None):
        user_id = str(user_id)
        with self._conn() as conn:
            conn.execute(
                """INSERT INTO user_requests (user_id, request_type, text, created_at)
                   VALUES (?, ?, ?, ?)""",
                (user_id, request_type, (text or "")[:500], time.time()),
            )

    # --- LLM usage ---

    def log_llm_usage(
        self,
        user_id,
        model=None,
        prompt_tokens=0,
        completion_tokens=0,
        total_tokens=0,
        cached=False,
        success=True,
        recommendations_count=0,
    ):
        user_id = str(user_id)
        with self._conn() as conn:
            conn.execute(
                """INSERT INTO llm_usage
                   (user_id, model, prompt_tokens, completion_tokens, total_tokens,
                    cached, success, recommendations_count, created_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    user_id,
                    model,
                    prompt_tokens or 0,
                    completion_tokens or 0,
                    total_tokens or 0,
                    1 if cached else 0,
                    1 if success else 0,
                    recommendations_count or 0,
                    time.time(),
                ),
            )

    # --- Admin reporting ---

    def _paginate(self, count_sql, count_args, data_sql, data_args, page, per_page):
        page = max(page, 0)
        offset = page * per_page
        with self._conn() as conn:
            total = conn.execute(count_sql, count_args).fetchone()[0]
            rows = conn.execute(
                f"{data_sql} LIMIT ? OFFSET ?",
                (*data_args, per_page, offset),
            ).fetchall()
        total_pages = max((total + per_page - 1) // per_page, 1)
        return [dict(r) for r in rows], total, total_pages

    def list_users(self, page=0, per_page=10):
        return self._paginate(
            "SELECT COUNT(*) FROM users",
            (),
            """SELECT user_id, username, first_name, total_downloads,
                      first_seen, last_seen, is_blocked
               FROM users ORDER BY last_seen DESC""",
            (),
            page,
            per_page,
        )

    def get_user_row(self, user_id):
        user_id = str(user_id)
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM users WHERE user_id=?", (user_id,)
            ).fetchone()
            return dict(row) if row else None

    def get_user_summary(self, user_id):
        user_id = str(user_id)
        user = self.get_user_row(user_id)
        if not user:
            return None
        with self._conn() as conn:
            downloads = conn.execute(
                "SELECT COUNT(*) AS c FROM download_history WHERE user_id=?",
                (user_id,),
            ).fetchone()["c"]
            requests = conn.execute(
                "SELECT COUNT(*) AS c FROM user_requests WHERE user_id=?",
                (user_id,),
            ).fetchone()["c"]
            llm = conn.execute(
                """SELECT COUNT(*) AS calls,
                          COALESCE(SUM(total_tokens), 0) AS tokens,
                          COALESCE(SUM(cached), 0) AS cached_calls
                   FROM llm_usage WHERE user_id=?""",
                (user_id,),
            ).fetchone()
            rate_1h = conn.execute(
                """SELECT COUNT(*) AS c FROM rate_limit_events
                   WHERE user_id=? AND created_at > ?""",
                (user_id, time.time() - 3600),
            ).fetchone()["c"]
        return {
            **user,
            "history_count": downloads,
            "request_count": requests,
            "llm_calls": llm["calls"],
            "llm_tokens": llm["tokens"],
            "llm_cached_calls": llm["cached_calls"],
            "downloads_last_hour": rate_1h,
        }

    def list_user_downloads(self, user_id, page=0, per_page=10):
        user_id = str(user_id)
        return self._paginate(
            "SELECT COUNT(*) FROM download_history WHERE user_id=?",
            (user_id,),
            """SELECT id, title, artist, album, platform, cached, created_at
               FROM download_history WHERE user_id=? ORDER BY created_at DESC""",
            (user_id,),
            page,
            per_page,
        )

    def list_user_requests(self, user_id, page=0, per_page=10):
        user_id = str(user_id)
        return self._paginate(
            "SELECT COUNT(*) FROM user_requests WHERE user_id=?",
            (user_id,),
            """SELECT id, request_type, text, created_at
               FROM user_requests WHERE user_id=? ORDER BY created_at DESC""",
            (user_id,),
            page,
            per_page,
        )

    def list_user_analytics(self, user_id, page=0, per_page=10):
        user_id = str(user_id)
        return self._paginate(
            "SELECT COUNT(*) FROM analytics_events WHERE user_id=?",
            (user_id,),
            """SELECT id, event_type, payload_json, created_at
               FROM analytics_events WHERE user_id=? ORDER BY created_at DESC""",
            (user_id,),
            page,
            per_page,
        )

    def list_user_llm_usage(self, user_id, page=0, per_page=10):
        user_id = str(user_id)
        return self._paginate(
            "SELECT COUNT(*) FROM llm_usage WHERE user_id=?",
            (user_id,),
            """SELECT id, model, prompt_tokens, completion_tokens, total_tokens,
                      cached, success, recommendations_count, created_at
               FROM llm_usage WHERE user_id=? ORDER BY created_at DESC""",
            (user_id,),
            page,
            per_page,
        )

    def list_recent_downloads(self, page=0, per_page=10):
        return self._paginate(
            "SELECT COUNT(*) FROM download_history",
            (),
            """SELECT dh.id, dh.user_id, u.username, dh.title, dh.artist,
                      dh.platform, dh.cached, dh.created_at
               FROM download_history dh
               LEFT JOIN users u ON u.user_id = dh.user_id
               ORDER BY dh.created_at DESC""",
            (),
            page,
            per_page,
        )

    def list_recent_requests(self, page=0, per_page=10):
        return self._paginate(
            "SELECT COUNT(*) FROM user_requests",
            (),
            """SELECT ur.id, ur.user_id, u.username, ur.request_type,
                      ur.text, ur.created_at
               FROM user_requests ur
               LEFT JOIN users u ON u.user_id = ur.user_id
               ORDER BY ur.created_at DESC""",
            (),
            page,
            per_page,
        )

    def list_recent_analytics(self, page=0, per_page=10):
        return self._paginate(
            "SELECT COUNT(*) FROM analytics_events",
            (),
            """SELECT ae.id, ae.user_id, u.username, ae.event_type,
                      ae.payload_json, ae.created_at
               FROM analytics_events ae
               LEFT JOIN users u ON u.user_id = ae.user_id
               ORDER BY ae.created_at DESC""",
            (),
            page,
            per_page,
        )

    def list_recent_llm_usage(self, page=0, per_page=10):
        return self._paginate(
            "SELECT COUNT(*) FROM llm_usage",
            (),
            """SELECT lu.id, lu.user_id, u.username, lu.model,
                      lu.prompt_tokens, lu.completion_tokens, lu.total_tokens,
                      lu.cached, lu.success, lu.recommendations_count, lu.created_at
               FROM llm_usage lu
               LEFT JOIN users u ON u.user_id = lu.user_id
               ORDER BY lu.created_at DESC""",
            (),
            page,
            per_page,
        )

    def list_cache_entries(self, page=0, per_page=10):
        now = time.time()
        return self._paginate(
            "SELECT COUNT(*) FROM cache_files WHERE expires_at > ?",
            (now,),
            """SELECT content_key, title, artist, size_bytes, hit_count,
                      expires_at, created_at
               FROM cache_files WHERE expires_at > ?
               ORDER BY hit_count DESC, created_at DESC""",
            (now,),
            page,
            per_page,
        )

    # --- User error reports ---

    def create_error_report(
        self,
        user_id,
        error_kind,
        error_code=None,
        user_message=None,
        context=None,
        username=None,
        first_name=None,
    ):
        user_id = str(user_id)
        now = time.time()
        with self._conn() as conn:
            cur = conn.execute(
                """INSERT INTO user_error_reports
                   (user_id, username, first_name, error_kind, error_code,
                    user_message, context_json, created_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    user_id,
                    username,
                    first_name,
                    error_kind,
                    error_code,
                    user_message,
                    json.dumps(context or {}, ensure_ascii=False),
                    now,
                ),
            )
            return cur.lastrowid

    def get_error_report(self, report_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM user_error_reports WHERE id=?", (int(report_id),)
            ).fetchone()
            return dict(row) if row else None

    def submit_error_report(self, report_id, user_id):
        user_id = str(user_id)
        now = time.time()
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM user_error_reports WHERE id=?", (int(report_id),)
            ).fetchone()
            if not row or str(row["user_id"]) != user_id:
                return None
            if row["submitted_at"]:
                return dict(row)
            conn.execute(
                "UPDATE user_error_reports SET submitted_at=? WHERE id=?",
                (now, int(report_id)),
            )
            row = conn.execute(
                "SELECT * FROM user_error_reports WHERE id=?", (int(report_id),)
            ).fetchone()
            return dict(row) if row else None

    def count_user_submitted_reports_since(self, user_id, since_ts):
        user_id = str(user_id)
        with self._conn() as conn:
            return conn.execute(
                """SELECT COUNT(*) AS c FROM user_error_reports
                   WHERE user_id=? AND submitted_at IS NOT NULL AND submitted_at >= ?""",
                (user_id, since_ts),
            ).fetchone()["c"]

    def list_error_reports(self, page=0, per_page=10, submitted_only=True):
        where = "WHERE submitted_at IS NOT NULL" if submitted_only else ""
        return self._paginate(
            f"SELECT COUNT(*) FROM user_error_reports {where}",
            (),
            f"""SELECT id, user_id, username, first_name, error_kind, error_code,
                       user_message, context_json, created_at, submitted_at
                FROM user_error_reports {where}
                ORDER BY COALESCE(submitted_at, created_at) DESC""",
            (),
            page,
            per_page,
        )

    def list_submitted_error_reports(self, since=None, limit=20, kind=None):
        """Submitted reports, newest first. ``since`` is a unix timestamp."""
        try:
            limit = int(limit)
        except (TypeError, ValueError):
            limit = 20
        limit = min(max(limit, 1), 100)
        clauses = ["submitted_at IS NOT NULL"]
        params = []
        if since is not None:
            clauses.append("submitted_at >= ?")
            params.append(float(since))
        kind = (kind or "").strip()
        if kind:
            clauses.append("error_kind = ?")
            params.append(kind)
        params.append(limit)
        sql = f"""SELECT id, user_id, username, first_name, error_kind, error_code,
                         user_message, context_json, created_at, submitted_at
                  FROM user_error_reports
                  WHERE {' AND '.join(clauses)}
                  ORDER BY submitted_at DESC
                  LIMIT ?"""
        with self._conn() as conn:
            rows = conn.execute(sql, params).fetchall()
        return [dict(row) for row in rows]

    # --- Support threads ---

    def open_support_thread(self, report_id, user_id):
        user_id = str(user_id)
        now = time.time()
        with self._conn() as conn:
            conn.execute(
                """UPDATE support_threads SET status='closed', closed_at=?
                   WHERE user_id=? AND status='open'""",
                (now, user_id),
            )
            cur = conn.execute(
                """INSERT INTO support_threads
                   (report_id, user_id, status, opened_at)
                   VALUES (?, ?, 'open', ?)""",
                (int(report_id), user_id, now),
            )
            return cur.lastrowid

    def get_thread(self, thread_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM support_threads WHERE id=?", (int(thread_id),)
            ).fetchone()
            return dict(row) if row else None

    def get_open_thread_for_user(self, user_id):
        user_id = str(user_id)
        with self._conn() as conn:
            row = conn.execute(
                """SELECT * FROM support_threads
                   WHERE user_id=? AND status='open'
                   ORDER BY opened_at DESC LIMIT 1""",
                (user_id,),
            ).fetchone()
            return dict(row) if row else None

    def get_open_thread_for_report(self, report_id):
        with self._conn() as conn:
            row = conn.execute(
                """SELECT * FROM support_threads
                   WHERE report_id=? AND status='open'
                   ORDER BY opened_at DESC LIMIT 1""",
                (int(report_id),),
            ).fetchone()
            return dict(row) if row else None

    def close_support_thread(self, thread_id):
        now = time.time()
        with self._conn() as conn:
            conn.execute(
                """UPDATE support_threads SET status='closed', closed_at=?
                   WHERE id=? AND status='open'""",
                (now, int(thread_id)),
            )

    def set_admin_support_session(self, admin_id, thread_id):
        admin_id = str(admin_id)
        now = time.time()
        with self._conn() as conn:
            conn.execute(
                """INSERT OR REPLACE INTO support_admin_sessions
                   (admin_id, thread_id, updated_at)
                   VALUES (?, ?, ?)""",
                (admin_id, int(thread_id), now),
            )

    def clear_admin_support_session(self, admin_id):
        admin_id = str(admin_id)
        with self._conn() as conn:
            conn.execute(
                "DELETE FROM support_admin_sessions WHERE admin_id=?",
                (admin_id,),
            )

    def get_admin_support_session(self, admin_id):
        admin_id = str(admin_id)
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM support_admin_sessions WHERE admin_id=?",
                (admin_id,),
            ).fetchone()
            return dict(row) if row else None

    def add_support_message(self, thread_id, from_role, text):
        with self._conn() as conn:
            conn.execute(
                """INSERT INTO support_messages (thread_id, from_role, text, created_at)
                   VALUES (?, ?, ?, ?)""",
                (int(thread_id), from_role, text, time.time()),
            )

    def count_support_messages(self, thread_id, from_role=None):
        with self._conn() as conn:
            if from_role:
                return conn.execute(
                    """SELECT COUNT(*) AS c FROM support_messages
                       WHERE thread_id=? AND from_role=?""",
                    (int(thread_id), from_role),
                ).fetchone()["c"]
            return conn.execute(
                "SELECT COUNT(*) AS c FROM support_messages WHERE thread_id=?",
                (int(thread_id),),
            ).fetchone()["c"]

    def global_report_summary(self):
        with self._conn() as conn:
            users = conn.execute("SELECT COUNT(*) AS c FROM users").fetchone()["c"]
            downloads = conn.execute(
                "SELECT COUNT(*) AS c FROM download_history"
            ).fetchone()["c"]
            requests = conn.execute(
                "SELECT COUNT(*) AS c FROM user_requests"
            ).fetchone()["c"]
            cached_dl, total_dl = self.cache_hit_rate()
            cache_entries = conn.execute(
                "SELECT COUNT(*) AS c FROM cache_files WHERE expires_at > ?",
                (time.time(),),
            ).fetchone()["c"]
            cache_hits = conn.execute(
                "SELECT COALESCE(SUM(hit_count), 0) AS c FROM cache_files"
            ).fetchone()["c"]
            llm = conn.execute(
                """SELECT COUNT(*) AS calls,
                          COALESCE(SUM(total_tokens), 0) AS tokens,
                          COALESCE(SUM(prompt_tokens), 0) AS prompt_tokens,
                          COALESCE(SUM(completion_tokens), 0) AS completion_tokens,
                          COALESCE(SUM(cached), 0) AS cached_calls,
                          COALESCE(SUM(CASE WHEN success=0 THEN 1 ELSE 0 END), 0) AS failed_calls
                   FROM llm_usage"""
            ).fetchone()
            events = conn.execute(
                """SELECT event_type, COUNT(*) AS cnt FROM analytics_events
                   GROUP BY event_type ORDER BY cnt DESC"""
            ).fetchall()
        return {
            "users": users,
            "downloads": downloads,
            "requests": requests,
            "cached_downloads": cached_dl,
            "total_downloads": total_dl,
            "cache_entries": cache_entries,
            "cache_hits": cache_hits,
            "llm_calls": llm["calls"],
            "llm_tokens": llm["tokens"],
            "llm_prompt_tokens": llm["prompt_tokens"],
            "llm_completion_tokens": llm["completion_tokens"],
            "llm_cached_calls": llm["cached_calls"],
            "llm_failed_calls": llm["failed_calls"],
            "event_breakdown": [dict(r) for r in events],
            "top_artists": self.top_artists(5),
            "top_songs": self.top_songs(5),
            "platforms": self.platform_breakdown(),
        }

    def _rows_to_dicts(self, conn, table, where="", args=(), limit=None, order=""):
        sql = f"SELECT * FROM {table}"
        if where:
            sql += f" WHERE {where}"
        if order:
            sql += f" ORDER BY {order}"
        if limit:
            sql += f" LIMIT {int(limit)}"
        return [dict(r) for r in conn.execute(sql, args).fetchall()]

    def export_all(self):
        now = time.time()
        with self._conn() as conn:
            analytics_total = conn.execute(
                "SELECT COUNT(*) FROM analytics_events"
            ).fetchone()[0]
            rate_total = conn.execute(
                "SELECT COUNT(*) FROM rate_limit_events"
            ).fetchone()[0]
            return {
                "exported_at": now,
                "truncation": {
                    "analytics_events": (
                        analytics_total
                        if analytics_total <= EXPORT_EVENT_LIMIT
                        else f"last {EXPORT_EVENT_LIMIT} of {analytics_total}"
                    ),
                    "rate_limit_events": (
                        rate_total
                        if rate_total <= EXPORT_EVENT_LIMIT
                        else f"last {EXPORT_EVENT_LIMIT} of {rate_total}"
                    ),
                },
                "summary": self.global_report_summary(),
                "users": self._rows_to_dicts(conn, "users", order="last_seen DESC"),
                "download_history": self._rows_to_dicts(
                    conn, "download_history", order="created_at DESC"
                ),
                "user_requests": self._rows_to_dicts(
                    conn, "user_requests", order="created_at DESC"
                ),
                "llm_usage": self._rows_to_dicts(
                    conn, "llm_usage", order="created_at DESC"
                ),
                "analytics_events": self._rows_to_dicts(
                    conn,
                    "analytics_events",
                    order="created_at DESC",
                    limit=EXPORT_EVENT_LIMIT,
                ),
                "rate_limit_events": self._rows_to_dicts(
                    conn,
                    "rate_limit_events",
                    order="created_at DESC",
                    limit=EXPORT_EVENT_LIMIT,
                ),
                "user_artist_stats": self._rows_to_dicts(conn, "user_artist_stats"),
                "cache_files": self._rows_to_dicts(conn, "cache_files"),
                "broadcast_pending": self._rows_to_dicts(conn, "broadcast_pending"),
                "subscriptions": self._rows_to_dicts(conn, "subscriptions"),
                "quota_bonuses": self._rows_to_dicts(conn, "quota_bonuses"),
                "payments": self._rows_to_dicts(conn, "payments"),
                "referrals": self._rows_to_dicts(conn, "referrals"),
                "changelog_entries": self._rows_to_dicts(
                    conn, "changelog_entries", order="created_at DESC"
                ),
            }

    # --- Subscriptions / quotas / payments / referrals ---

    def user_exists(self, user_id):
        user_id = str(user_id)
        with self._conn() as conn:
            row = conn.execute(
                "SELECT 1 AS ok FROM users WHERE user_id=?", (user_id,)
            ).fetchone()
            return bool(row)

    def get_active_subscription(self, user_id, now=None):
        user_id = str(user_id)
        now = time.time() if now is None else float(now)
        with self._conn() as conn:
            row = conn.execute(
                """SELECT * FROM subscriptions
                   WHERE user_id=? AND expires_at > ?
                   ORDER BY
                     CASE tier WHEN 'unlimited' THEN 2 WHEN 'premium' THEN 1 ELSE 0 END DESC,
                     expires_at DESC
                   LIMIT 1""",
                (user_id, now),
            ).fetchone()
            return dict(row) if row else None

    def grant_subscription(self, user_id, tier, days, source="manual", now=None):
        """Extend tier by ``days`` from max(now, current expiry of same or lower tier)."""
        user_id = str(user_id)
        tier = (tier or "premium").strip().lower()
        if tier not in ("premium", "unlimited"):
            raise ValueError(f"unsupported tier: {tier}")
        days = max(int(days), 1)
        now = time.time() if now is None else float(now)
        with self._conn() as conn:
            return self._insert_subscription(conn, user_id, tier, days, source, now)

    @staticmethod
    def _insert_subscription(conn, user_id, tier, days, source, now):
        row = conn.execute(
            """SELECT expires_at FROM subscriptions
               WHERE user_id=? AND tier=? AND expires_at > ?
               ORDER BY expires_at DESC LIMIT 1""",
            (user_id, tier, now),
        ).fetchone()
        base = float(row["expires_at"]) if row else now
        expires_at = base + days * 86400
        cur = conn.execute(
            """INSERT INTO subscriptions
               (user_id, tier, starts_at, expires_at, source, created_at)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (user_id, tier, now, expires_at, source, now),
        )
        return {
            "id": cur.lastrowid,
            "user_id": user_id,
            "tier": tier,
            "starts_at": now,
            "expires_at": expires_at,
            "source": source,
        }

    @staticmethod
    def _revoke_subscription(conn, subscription_id, days):
        """Remove ``days`` from a grant and from later grants stacked on top of it."""
        row = conn.execute(
            "SELECT * FROM subscriptions WHERE id=?", (subscription_id,),
        ).fetchone()
        if not row:
            return
        seconds = int(days) * 86400
        chain_end = float(row["expires_at"])
        conn.execute(
            "UPDATE subscriptions SET expires_at=expires_at-? WHERE id=?",
            (seconds, subscription_id),
        )
        later = conn.execute(
            """SELECT id, starts_at, expires_at FROM subscriptions
               WHERE user_id=? AND tier=? AND id>? ORDER BY id""",
            (row["user_id"], row["tier"], subscription_id),
        ).fetchall()
        for grant in later:
            if float(grant["starts_at"]) >= chain_end:
                break  # Bought after the refunded period ended: not stacked on it.
            chain_end = max(chain_end, float(grant["expires_at"]))
            conn.execute(
                "UPDATE subscriptions SET expires_at=expires_at-? WHERE id=?",
                (seconds, grant["id"]),
            )

    def add_quota_bonus(self, user_id, day, amount, source="manual"):
        user_id = str(user_id)
        amount = int(amount)
        now = time.time()
        with self._conn() as conn:
            cur = conn.execute(
                """INSERT INTO quota_bonuses (user_id, day, amount, source, created_at)
                   VALUES (?, ?, ?, ?, ?)""",
                (user_id, day, amount, source, now),
            )
            return cur.lastrowid

    def sum_quota_bonuses(self, user_id, day):
        user_id = str(user_id)
        with self._conn() as conn:
            return conn.execute(
                """SELECT COALESCE(SUM(amount), 0) AS s FROM quota_bonuses
                   WHERE user_id=? AND day=?""",
                (user_id, day),
            ).fetchone()["s"]

    def record_payment(
        self,
        user_id,
        provider,
        kind,
        amount,
        currency,
        telegram_charge_id=None,
        status="paid",
    ):
        user_id = str(user_id)
        now = time.time()
        with self._conn() as conn:
            if telegram_charge_id:
                existing = conn.execute(
                    "SELECT * FROM payments WHERE telegram_charge_id=?",
                    (telegram_charge_id,),
                ).fetchone()
                if existing:
                    return dict(existing), False
            cur = conn.execute(
                """INSERT INTO payments
                   (user_id, provider, kind, amount, currency, telegram_charge_id, status, created_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    user_id,
                    provider,
                    kind,
                    int(amount or 0),
                    currency,
                    telegram_charge_id,
                    status,
                    now,
                ),
            )
            row = conn.execute(
                "SELECT * FROM payments WHERE id=?", (cur.lastrowid,)
            ).fetchone()
            return dict(row), True

    def apply_star_purchase(
        self, user_id, kind, amount, currency, charge_id, grant, now=None,
    ):
        """Record a paid charge and deliver it in one transaction.

        Either both happen or neither does, so a crash can't leave a user charged
        with nothing delivered. ``grant`` is one of:
        ``{"type": "bonus", "amount", "day"}``, ``{"type": "subscription", "tier",
        "days"}``, ``{"type": "gift", "tier", "days", "code"}``.
        Returns ``(payment_row, created, result)``; ``created`` is False for a charge
        that was already applied.
        """
        if not charge_id:
            raise ValueError("charge_id is required")
        user_id = str(user_id)
        now = time.time() if now is None else float(now)
        with self._conn() as conn:
            conn.execute("BEGIN IMMEDIATE")
            existing = conn.execute(
                "SELECT * FROM payments WHERE telegram_charge_id=?", (charge_id,),
            ).fetchone()
            if existing:
                return dict(existing), False, None

            grant_type = grant["type"]
            if grant_type == "bonus":
                cur = conn.execute(
                    """INSERT INTO quota_bonuses (user_id, day, amount, source, created_at)
                       VALUES (?, ?, ?, 'stars', ?)""",
                    (user_id, grant["day"], int(grant["amount"]), now),
                )
                grant_ref, grant_days = cur.lastrowid, None
                result = {"type": "bonus", "amount": int(grant["amount"]), "day": grant["day"]}
            elif grant_type == "subscription":
                sub = self._insert_subscription(
                    conn, user_id, grant["tier"], int(grant["days"]), "stars", now,
                )
                grant_ref, grant_days = sub["id"], int(grant["days"])
                result = {
                    "type": "subscription",
                    "tier": sub["tier"],
                    "expires_at": sub["expires_at"],
                }
            elif grant_type == "gift":
                cur = conn.execute(
                    """INSERT INTO gift_codes (code, buyer_id, tier, days, created_at)
                       VALUES (?, ?, ?, ?, ?)""",
                    (grant["code"], user_id, grant["tier"], int(grant["days"]), now),
                )
                grant_ref, grant_days = cur.lastrowid, int(grant["days"])
                result = {"type": "gift", "code": grant["code"], "days": grant_days}
            else:
                raise ValueError(f"unknown grant type: {grant_type}")

            cur = conn.execute(
                """INSERT INTO payments
                   (user_id, provider, kind, amount, currency, telegram_charge_id, status,
                    created_at, grant_type, grant_ref, grant_days)
                   VALUES (?, 'stars', ?, ?, ?, ?, 'paid', ?, ?, ?, ?)""",
                (
                    user_id, kind, int(amount or 0), currency, charge_id,
                    now, grant_type, grant_ref, grant_days,
                ),
            )
            row = conn.execute(
                "SELECT * FROM payments WHERE id=?", (cur.lastrowid,),
            ).fetchone()
            return dict(row), True, result

    def get_payment(self, payment_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM payments WHERE id=?", (int(payment_id),),
            ).fetchone()
            return dict(row) if row else None

    def get_payment_by_charge(self, charge_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM payments WHERE telegram_charge_id=?", (charge_id,),
            ).fetchone()
            return dict(row) if row else None

    def list_star_payments(self, user_id=None, limit=20):
        where, params = "provider='stars'", []
        if user_id is not None:
            where += " AND user_id=?"
            params.append(str(user_id))
        with self._conn() as conn:
            rows = conn.execute(
                f"SELECT * FROM payments WHERE {where} ORDER BY id DESC LIMIT ?",
                (*params, int(limit)),
            ).fetchall()
            return [dict(r) for r in rows]

    def revoke_star_purchase(self, charge_id, now=None):
        """Mark a charge refunded and take back what it delivered, in one transaction.

        Returns ``(payment_row, changed, gift_recipient_id)``. ``changed`` is False
        when the charge is unknown or was already refunded.
        """
        now = time.time() if now is None else float(now)
        with self._conn() as conn:
            conn.execute("BEGIN IMMEDIATE")
            row = conn.execute(
                "SELECT * FROM payments WHERE telegram_charge_id=?", (charge_id,),
            ).fetchone()
            if not row:
                return None, False, None
            if row["status"] == "refunded":
                return dict(row), False, None

            grant_type, grant_ref = row["grant_type"], row["grant_ref"]
            recipient = None
            if grant_type == "bonus":
                conn.execute("DELETE FROM quota_bonuses WHERE id=?", (grant_ref,))
            elif grant_type == "subscription":
                self._revoke_subscription(conn, grant_ref, row["grant_days"])
            elif grant_type == "gift":
                gift = conn.execute(
                    "SELECT * FROM gift_codes WHERE id=?", (grant_ref,),
                ).fetchone()
                if gift:
                    conn.execute(
                        "UPDATE gift_codes SET revoked_at=? WHERE id=?", (now, grant_ref),
                    )
                    if gift["subscription_id"]:
                        self._revoke_subscription(conn, gift["subscription_id"], gift["days"])
                        recipient = gift["redeemed_by"]
            conn.execute(
                "UPDATE payments SET status='refunded', refunded_at=? WHERE id=?",
                (now, row["id"]),
            )
            updated = conn.execute(
                "SELECT * FROM payments WHERE id=?", (row["id"],),
            ).fetchone()
            return dict(updated), True, recipient

    def redeem_gift_code(self, code, user_id, now=None):
        """Return ``(status, gift_row, subscription)``.

        ``status`` is ``ok``, ``invalid`` (unknown or refunded) or ``used``.
        """
        user_id = str(user_id)
        now = time.time() if now is None else float(now)
        with self._conn() as conn:
            conn.execute("BEGIN IMMEDIATE")
            gift = conn.execute(
                "SELECT * FROM gift_codes WHERE code=?", (code,),
            ).fetchone()
            if not gift or gift["revoked_at"]:
                return "invalid", None, None
            if gift["redeemed_by"]:
                return "used", dict(gift), None
            sub = self._insert_subscription(
                conn, user_id, gift["tier"], int(gift["days"]), f"gift:{gift['id']}", now,
            )
            conn.execute(
                """UPDATE gift_codes SET redeemed_by=?, redeemed_at=?, subscription_id=?
                   WHERE id=?""",
                (user_id, now, sub["id"], gift["id"]),
            )
            return "ok", dict(gift), sub

    # --- Weekly mix ---

    def get_weekly_mix_enabled(self, user_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT weekly_mix_enabled FROM users WHERE user_id=?", (str(user_id),),
            ).fetchone()
            return bool(row and row["weekly_mix_enabled"])

    def set_weekly_mix(self, user_id, enabled):
        user_id = str(user_id)
        self.touch_user(user_id)
        with self._conn() as conn:
            conn.execute(
                "UPDATE users SET weekly_mix_enabled=? WHERE user_id=?",
                (1 if enabled else 0, user_id),
            )

    def get_mix_frequency(self, user_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT mix_frequency FROM users WHERE user_id=?", (str(user_id),),
            ).fetchone()
        freq = row["mix_frequency"] if row else None
        return freq if freq in MIX_INTERVALS else "weekly"

    def set_mix_frequency(self, user_id, frequency):
        if frequency not in MIX_INTERVALS:
            raise ValueError(f"unknown mix frequency: {frequency}")
        user_id = str(user_id)
        self.touch_user(user_id)
        with self._conn() as conn:
            conn.execute(
                "UPDATE users SET mix_frequency=? WHERE user_id=?", (frequency, user_id),
            )

    def list_weekly_mix_due(self, now, interval=None):
        """Users whose mix is due. ``interval`` overrides each user's frequency."""
        if interval is not None:
            cutoff, args = "?", (float(now) - interval,)
        else:
            cutoff = "? - CASE mix_frequency WHEN 'daily' THEN ? ELSE ? END"
            args = (float(now), MIX_INTERVALS["daily"], MIX_INTERVALS["weekly"])
        with self._conn() as conn:
            rows = conn.execute(
                f"""SELECT user_id FROM users
                   WHERE weekly_mix_enabled=1 AND is_blocked=0
                     AND (weekly_mix_last_sent IS NULL OR weekly_mix_last_sent<={cutoff})""",
                args,
            ).fetchall()
            return [r["user_id"] for r in rows]

    def claim_weekly_mix(self, user_id, now, interval=None):
        """Atomically claim this period's send.

        ``interval`` defaults to the user's own frequency (daily or weekly).
        Returns the previous send time (None if never sent), or False when the user
        opted out or a mix was already sent inside the interval.
        """
        user_id = str(user_id)
        with self._conn() as conn:
            conn.execute("BEGIN IMMEDIATE")
            row = conn.execute(
                """SELECT weekly_mix_enabled, weekly_mix_last_sent, mix_frequency
                   FROM users WHERE user_id=?""",
                (user_id,),
            ).fetchone()
            if not row or not row["weekly_mix_enabled"]:
                return False
            if interval is None:
                interval = MIX_INTERVALS.get(row["mix_frequency"], MIX_INTERVALS["weekly"])
            previous = row["weekly_mix_last_sent"]
            if previous is not None and float(previous) > float(now) - interval:
                return False
            conn.execute(
                "UPDATE users SET weekly_mix_last_sent=? WHERE user_id=?",
                (float(now), user_id),
            )
            return previous

    def release_weekly_mix(self, user_id, previous):
        with self._conn() as conn:
            conn.execute(
                "UPDATE users SET weekly_mix_last_sent=? WHERE user_id=?",
                (previous, str(user_id)),
            )

    def save_weekly_mix_items(self, user_id, picks, now=None):
        user_id = str(user_id)
        now = time.time() if now is None else float(now)
        with self._conn() as conn:
            conn.execute(
                "DELETE FROM weekly_mix_items WHERE user_id=? AND created_at<?",
                (user_id, now - 60 * 86400),
            )
            return [
                conn.execute(
                    """INSERT INTO weekly_mix_items (user_id, title, artist, created_at)
                       VALUES (?, ?, ?, ?)""",
                    (user_id, p["title"], p.get("artist"), now),
                ).lastrowid
                for p in picks
            ]

    def get_weekly_mix_item(self, item_id, user_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM weekly_mix_items WHERE id=? AND user_id=?",
                (int(item_id), str(user_id)),
            ).fetchone()
            return dict(row) if row else None

    def recent_mix_pairs(self, user_id, days=30, now=None):
        """``(title, artist)`` pairs already sent in a mix inside the window."""
        now = time.time() if now is None else float(now)
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT title, artist FROM weekly_mix_items
                   WHERE user_id=? AND created_at>=?""",
                (str(user_id), now - days * 86400),
            ).fetchall()
            return [(r["title"], r["artist"] or "") for r in rows]

    def set_mix_feedback(self, user_id, item_id, rating):
        """Rate one of the user's own mix picks. Returns the item, or None if not theirs."""
        item = self.get_weekly_mix_item(item_id, user_id)
        if not item:
            return None
        rating = 1 if int(rating) > 0 else -1
        with self._conn() as conn:
            conn.execute(
                """INSERT INTO mix_feedback
                   (user_id, item_id, title, artist, rating, created_at)
                   VALUES (?, ?, ?, ?, ?, ?)
                   ON CONFLICT(user_id, item_id)
                   DO UPDATE SET rating=excluded.rating, created_at=excluded.created_at""",
                (str(user_id), int(item_id), item["title"], item["artist"], rating, time.time()),
            )
        return item

    def mix_feedback_summary(self, user_id, limit=200):
        """Liked and disliked pairs, plus artists disliked twice and never liked."""
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT title, artist, rating FROM mix_feedback
                   WHERE user_id=? ORDER BY created_at DESC LIMIT ?""",
                (str(user_id), limit),
            ).fetchall()
        liked, disliked, artist_score = [], [], {}
        for r in rows:
            pair = (r["title"], r["artist"] or "")
            (liked if r["rating"] > 0 else disliked).append(pair)
            key = (r["artist"] or "").strip().lower()
            if key:
                ups, downs = artist_score.get(key, (0, 0))
                artist_score[key] = (ups + (r["rating"] > 0), downs + (r["rating"] < 0))
        disliked_artists = {a for a, (ups, downs) in artist_score.items() if downs >= 2 and not ups}
        return {"liked": liked, "disliked": disliked, "disliked_artists": disliked_artists}

    def recent_releases_for_user(self, user_id, days=14, limit=5, now=None):
        """Followed artists' albums by actual release date, so baselines don't count."""
        now = time.time() if now is None else float(now)
        since = time.strftime("%Y-%m-%d", time.gmtime(now - days * 86400))
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT f.artist_name, r.title, r.release_date
                   FROM followed_artists f
                   JOIN artist_releases r ON r.deezer_artist_id=f.deezer_artist_id
                   WHERE f.user_id=? AND r.release_date>=?
                   ORDER BY r.release_date DESC LIMIT ?""",
                (str(user_id), since, int(limit)),
            ).fetchall()
            return [dict(r) for r in rows]

    def create_referral(self, inviter_id, invited_id):
        """Insert a pending referral. Returns True if created, False if rejected."""
        inviter_id = str(inviter_id)
        invited_id = str(invited_id)
        if inviter_id == invited_id:
            return False
        now = time.time()
        with self._conn() as conn:
            existing = conn.execute(
                "SELECT 1 FROM referrals WHERE invited_id=?", (invited_id,)
            ).fetchone()
            if existing:
                return False
            # Invited user must be brand-new (no prior downloads and no prior first_seen
            # older than a few seconds is handled by caller). Here we reject if they
            # already appear in download_history.
            history = conn.execute(
                "SELECT 1 FROM download_history WHERE user_id=? LIMIT 1",
                (invited_id,),
            ).fetchone()
            if history:
                return False
            try:
                conn.execute(
                    """INSERT INTO referrals (inviter_id, invited_id, credited, created_at)
                       VALUES (?, ?, 0, ?)""",
                    (inviter_id, invited_id, now),
                )
            except sqlite3.IntegrityError:
                return False
            return True

    def get_pending_referral_for_invitee(self, invited_id):
        invited_id = str(invited_id)
        with self._conn() as conn:
            row = conn.execute(
                """SELECT * FROM referrals WHERE invited_id=? AND credited=0""",
                (invited_id,),
            ).fetchone()
            return dict(row) if row else None

    def credit_referral(self, invited_id):
        """Mark referral credited. Returns inviter_id or None."""
        invited_id = str(invited_id)
        now = time.time()
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM referrals WHERE invited_id=? AND credited=0",
                (invited_id,),
            ).fetchone()
            if not row:
                return None
            conn.execute(
                "UPDATE referrals SET credited=1 WHERE id=?",
                (row["id"],),
            )
            return str(row["inviter_id"])

    def count_credited_referrals(self, inviter_id):
        inviter_id = str(inviter_id)
        with self._conn() as conn:
            return conn.execute(
                "SELECT COUNT(*) AS c FROM referrals WHERE inviter_id=? AND credited=1",
                (inviter_id,),
            ).fetchone()["c"]

    def count_pending_referrals(self, inviter_id):
        inviter_id = str(inviter_id)
        with self._conn() as conn:
            return conn.execute(
                "SELECT COUNT(*) AS c FROM referrals WHERE inviter_id=? AND credited=0",
                (inviter_id,),
            ).fetchone()["c"]

    # --- Followed artists ---

    def follow_artist(self, user_id, artist_name, deezer_artist_id, image_url=None):
        user_id = str(user_id)
        now = time.time()
        with self._conn() as conn:
            try:
                conn.execute(
                    """INSERT INTO followed_artists
                       (user_id, artist_name, deezer_artist_id, artist_image_url, created_at)
                       VALUES (?, ?, ?, ?, ?)""",
                    (user_id, artist_name, deezer_artist_id, image_url, now),
                )
                return True
            except sqlite3.IntegrityError:
                return False

    def unfollow_artist(self, user_id, deezer_artist_id):
        user_id = str(user_id)
        with self._conn() as conn:
            cur = conn.execute(
                "DELETE FROM followed_artists WHERE user_id=? AND deezer_artist_id=?",
                (user_id, deezer_artist_id),
            )
            return cur.rowcount > 0

    def is_following(self, user_id, deezer_artist_id):
        user_id = str(user_id)
        with self._conn() as conn:
            row = conn.execute(
                "SELECT 1 FROM followed_artists WHERE user_id=? AND deezer_artist_id=?",
                (user_id, deezer_artist_id),
            ).fetchone()
            return bool(row)

    def list_followed_artists(self, user_id):
        user_id = str(user_id)
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT * FROM followed_artists WHERE user_id=?
                   ORDER BY created_at DESC""",
                (user_id,),
            ).fetchall()
            return [dict(r) for r in rows]

    def get_all_followed_artist_ids(self):
        with self._conn() as conn:
            rows = conn.execute(
                "SELECT DISTINCT deezer_artist_id FROM followed_artists",
            ).fetchall()
            return [r["deezer_artist_id"] for r in rows]

    def list_followed_artists_distinct(self):
        """(deezer_artist_id, artist_name) for every artist anyone follows."""
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT deezer_artist_id, MAX(artist_name) AS artist_name
                   FROM followed_artists GROUP BY deezer_artist_id""",
            ).fetchall()
            return [(r["deezer_artist_id"], r["artist_name"]) for r in rows]

    def upsert_release_feed(self, rows):
        now = time.time()
        with self._conn() as conn:
            conn.executemany(
                """INSERT INTO release_feed
                   (album_id, artist_id, artist_name, title, release_date,
                    record_type, link, refreshed_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                   ON CONFLICT(album_id) DO UPDATE SET
                     artist_name=excluded.artist_name, title=excluded.title,
                     release_date=excluded.release_date,
                     record_type=excluded.record_type, link=excluded.link,
                     refreshed_at=excluded.refreshed_at""",
                [
                    (r["album_id"], r["artist_id"], r["artist_name"], r["title"],
                     r["release_date"], r.get("record_type"), r["link"], now)
                    for r in rows
                ],
            )

    def prune_release_feed(self, oldest_date):
        with self._conn() as conn:
            conn.execute("DELETE FROM release_feed WHERE release_date < ?", (oldest_date,))

    def list_release_feed(self, oldest_date, limit=15):
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT * FROM release_feed WHERE release_date >= ?
                   ORDER BY release_date DESC, refreshed_at DESC LIMIT ?""",
                (oldest_date, limit),
            ).fetchall()
            return [dict(r) for r in rows]

    def set_artist_alerts_muted(self, user_id, deezer_artist_id, muted):
        """Mute or unmute new-release alerts for one followed artist."""
        with self._conn() as conn:
            cur = conn.execute(
                """UPDATE followed_artists SET alerts_muted=?
                   WHERE user_id=? AND deezer_artist_id=?""",
                (1 if muted else 0, str(user_id), str(deezer_artist_id)),
            )
            return cur.rowcount > 0

    def get_followers(self, deezer_artist_id):
        """Followers who still want new-release alerts for this artist."""
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT user_id, created_at FROM followed_artists
                   WHERE deezer_artist_id=? AND COALESCE(alerts_muted, 0)=0""",
                (deezer_artist_id,),
            ).fetchall()
            return [(r["user_id"], r["created_at"]) for r in rows]

    def has_release_baseline(self, deezer_artist_id):
        with self._conn() as conn:
            row = conn.execute(
                """SELECT 1 FROM artist_releases
                   WHERE deezer_artist_id=? LIMIT 1""",
                (deezer_artist_id,),
            ).fetchone()
            return bool(row)

    def is_release_notified(self, deezer_artist_id, deezer_album_id):
        with self._conn() as conn:
            row = conn.execute(
                """SELECT 1 FROM artist_releases
                   WHERE deezer_artist_id=? AND deezer_album_id=?""",
                (deezer_artist_id, deezer_album_id),
            ).fetchone()
            return bool(row)

    def mark_release_notified(self, deezer_artist_id, deezer_album_id, title,
                              release_date=None):
        now = time.time()
        with self._conn() as conn:
            conn.execute(
                """INSERT OR IGNORE INTO artist_releases
                   (deezer_artist_id, deezer_album_id, title, release_date, notified_at)
                   VALUES (?, ?, ?, ?, ?)""",
                (deezer_artist_id, deezer_album_id, title, release_date, now),
            )

    # --- User music submissions ---

    def create_user_music_submission(
        self,
        user_id,
        title,
        artist,
        genre,
        audio_path,
        artwork_path=None,
        telegram_audio_file_id=None,
    ):
        user_id = str(user_id)
        now = time.time()
        with self._conn() as conn:
            cur = conn.execute(
                """INSERT INTO user_music_submissions
                   (user_id, status, title, artist, genre, audio_path, artwork_path,
                    telegram_audio_file_id, quota_bonus_granted, created_at, updated_at)
                   VALUES (?, 'pending', ?, ?, ?, ?, ?, ?, 0, ?, ?)""",
                (
                    user_id,
                    (title or "").strip(),
                    (artist or "").strip(),
                    (genre or "").strip() or None,
                    audio_path,
                    artwork_path,
                    telegram_audio_file_id,
                    now,
                    now,
                ),
            )
            return cur.lastrowid

    def get_user_music_submission(self, submission_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM user_music_submissions WHERE id=?",
                (int(submission_id),),
            ).fetchone()
            return dict(row) if row else None

    def get_approved_user_music_submission(self, submission_id):
        with self._conn() as conn:
            row = conn.execute(
                """SELECT * FROM user_music_submissions
                   WHERE id=? AND status='approved'""",
                (int(submission_id),),
            ).fetchone()
            return dict(row) if row else None

    def update_user_music_submission(self, submission_id, **fields):
        allowed = {
            "status", "title", "artist", "genre", "audio_path", "artwork_path",
            "telegram_audio_file_id", "admin_id", "reviewed_at", "reject_reason",
            "quota_bonus_granted", "updated_at",
        }
        updates = {k: v for k, v in fields.items() if k in allowed}
        if not updates:
            return False
        updates["updated_at"] = time.time()
        cols = ", ".join(f"{k}=?" for k in updates)
        with self._conn() as conn:
            cur = conn.execute(
                f"UPDATE user_music_submissions SET {cols} WHERE id=?",
                (*updates.values(), int(submission_id)),
            )
            return cur.rowcount > 0

    def count_user_pending_music_submissions(self, user_id):
        user_id = str(user_id)
        with self._conn() as conn:
            return conn.execute(
                """SELECT COUNT(*) AS c FROM user_music_submissions
                   WHERE user_id=? AND status='pending'""",
                (user_id,),
            ).fetchone()["c"]

    def count_user_pending_music_submissions_since(self, user_id, since_ts):
        user_id = str(user_id)
        with self._conn() as conn:
            return conn.execute(
                """SELECT COUNT(*) AS c FROM user_music_submissions
                   WHERE user_id=? AND status='pending' AND created_at >= ?""",
                (user_id, float(since_ts)),
            ).fetchone()["c"]

    def list_user_music_submissions(self, user_id, page=0, per_page=10):
        user_id = str(user_id)
        return self._paginate(
            "SELECT COUNT(*) FROM user_music_submissions WHERE user_id=?",
            (user_id,),
            """SELECT id, status, title, artist, genre, created_at, reviewed_at
               FROM user_music_submissions WHERE user_id=?
               ORDER BY created_at DESC""",
            (user_id,),
            page,
            per_page,
        )

    def list_pending_user_music_submissions(self, page=0, per_page=10):
        return self._paginate(
            "SELECT COUNT(*) FROM user_music_submissions WHERE status='pending'",
            (),
            """SELECT s.id, s.user_id, s.title, s.artist, s.genre, s.created_at,
                      u.username, u.first_name
               FROM user_music_submissions s
               LEFT JOIN users u ON u.user_id = s.user_id
               WHERE s.status='pending'
               ORDER BY s.created_at ASC""",
            (),
            page,
            per_page,
        )

    # --- Changelog entries (skipped / partial / broadcast) ---

    @staticmethod
    def _decode_skipped_langs(raw):
        if not raw:
            return []
        try:
            data = json.loads(raw)
        except (TypeError, ValueError):
            return []
        return [str(x) for x in data] if isinstance(data, list) else []

    def _changelog_row(self, row):
        if not row:
            return None
        d = dict(row)
        d["skipped_langs"] = self._decode_skipped_langs(d.get("skipped_langs"))
        return d

    def create_changelog_entry(
        self, notes, source="pending", status="skipped", skipped_langs=None
    ):
        now = time.time()
        langs = json.dumps(list(skipped_langs)) if skipped_langs else None
        with self._conn() as conn:
            cur = conn.execute(
                """INSERT INTO changelog_entries
                   (notes, source, status, skipped_langs, created_at, updated_at)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                ((notes or "").strip(), source, status, langs, now, now),
            )
            return cur.lastrowid

    def get_changelog_entry(self, entry_id):
        with self._conn() as conn:
            row = conn.execute(
                "SELECT * FROM changelog_entries WHERE id=?", (int(entry_id),)
            ).fetchone()
        return self._changelog_row(row)

    def update_changelog_entry(self, entry_id, **fields):
        allowed = {"notes", "source", "status", "skipped_langs", "broadcast_at"}
        updates = {k: v for k, v in fields.items() if k in allowed}
        if not updates:
            return False
        if "skipped_langs" in updates:
            langs = updates["skipped_langs"]
            updates["skipped_langs"] = json.dumps(list(langs)) if langs else None
        updates["updated_at"] = time.time()
        cols = ", ".join(f"{k}=?" for k in updates)
        with self._conn() as conn:
            cur = conn.execute(
                f"UPDATE changelog_entries SET {cols} WHERE id=?",
                (*updates.values(), int(entry_id)),
            )
            return cur.rowcount > 0

    def list_changelog_entries(self, status_in=("skipped", "partial"), page=0, per_page=5):
        statuses = tuple(status_in) if status_in else ()
        where = ""
        if statuses:
            where = "WHERE status IN (%s)" % ",".join("?" for _ in statuses)
        rows, total, total_pages = self._paginate(
            f"SELECT COUNT(*) FROM changelog_entries {where}",
            statuses,
            f"SELECT * FROM changelog_entries {where} ORDER BY created_at DESC",
            statuses,
            page,
            per_page,
        )
        for r in rows:
            r["skipped_langs"] = self._decode_skipped_langs(r.get("skipped_langs"))
        return rows, total, total_pages

    def count_skipped_changelogs(self):
        with self._conn() as conn:
            return conn.execute(
                """SELECT COUNT(*) AS c FROM changelog_entries
                   WHERE status IN ('skipped', 'partial')"""
            ).fetchone()["c"]

    def delete_changelog_entry(self, entry_id):
        with self._conn() as conn:
            cur = conn.execute(
                "DELETE FROM changelog_entries WHERE id=?", (int(entry_id),)
            )
            return cur.rowcount > 0

    def search_approved_user_music(self, query, limit=5, min_score=0.45):
        import re

        q = (query or "").strip().lower()
        if len(q) < 2:
            return []
        try:
            limit = min(max(int(limit), 1), 20)
        except (TypeError, ValueError):
            limit = 5
        tokens = [
            t for t in re.findall(r"[\w\u0600-\u06ff]+", q, flags=re.UNICODE)
            if len(t) >= 2
        ]
        if not tokens:
            tokens = [q]
        with self._conn() as conn:
            rows = conn.execute(
                """SELECT id, title, artist, genre, artwork_path, reviewed_at
                   FROM user_music_submissions
                   WHERE status='approved'""",
            ).fetchall()
        scored = []
        for row in rows:
            r = dict(row)
            hay = f"{r.get('title') or ''} {r.get('artist') or ''}".lower()
            if not hay.strip():
                continue
            hits = sum(1 for t in tokens if t in hay)
            if hits == 0 and q not in hay:
                continue
            score = hits / max(len(tokens), 1)
            if q in hay:
                score += 0.25
            compact_q = re.sub(r"\s+", "", q)
            compact_hay = re.sub(r"\s+", "", hay)
            if compact_q and compact_q in compact_hay:
                score += 0.15
            if score < min_score:
                continue
            scored.append((score, float(r.get("reviewed_at") or 0), r))
        scored.sort(key=lambda item: (-item[0], -item[1]))
        return [r for _s, _t, r in scored[:limit]]

