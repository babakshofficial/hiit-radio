# HIIT Radio — architecture

Telegram bot + optional FastAPI backend + Next.js Mini App. Single SQLite database (`hiit_radio.db` or `DATABASE_PATH`).

## Processes

| Process | Entry | Role |
|---------|--------|------|
| Bot | `main.py` | Commands, callbacks, downloads, admin, Stars payments |
| API | `api/main.py` (uvicorn) | Web/Mini App auth, jobs, file URLs |
| Web | `web/` (Next.js) | Mini App UI |

Set `MENU_BUTTON_MODE=commands` (default) or `webapp` with HTTPS `WEBAPP_URL`.

## Download path

1. User sends link or text → `TrackMetadata.create` (Apple/Spotify/Deezer/catalog/community).
2. `DownloadOrchestrator.get_or_download` → cache → `MusicDownloader.download_song` (YouTube/SoundCloud).
3. Artwork watermark, MP3 tags, Telegram send; history and quota in SQLite.

## Data

- **Users:** language, commands_lang, quota, subscriptions, favorites, follows.
- **Cache:** file paths + optional `telegram_file_id`.
- **Community:** `user_music_submissions` → approved tracks in catalog search.
- **Genre browse:** `browse.py` reads Deezer `/genre` (cached 24h, built-in fallback list) and `/chart/{id}/tracks` (cached 1h); picks are copied before download so the shared cache isn't mutated. `brw:*` callbacks; "Download all" uses `process_playlist`.
- **New releases feed:** `new_releases.refresh` (daily job, or in the background when `/new` finds it stale) asks Deezer for the latest albums of followed artists plus the week's top 20 chart artists (matched by exact name) and stores the last 14 days in `release_feed`. `/new` only reads that table.
- **Track captions:** `social_proof.track_caption` counts `favorites` (by `content_key`) and `download_history` (case/space-insensitive title + artist) for the audio caption; failures return no caption so delivery never blocks.
- **Charts:** `charts.py` ranks `download_history` in non-overlapping rolling windows (24h or 7 days) stepping back from now: window 1 gives `previous_rank`, up to 12 weekly windows give peak and weeks on chart. No snapshots or jobs; results are cached 10 minutes in memory. Served by `/top` in the bot and `GET /top?kind=songs|artists` in the API.
- **Playlists:** `playlists` (owner, name, public flag, share token) → `playlist_items` (ordered by `position`, unique per track `content_key`) and `playlist_follows`. Bot UI in `user_playlists.py` (`upl:*` callbacks); "Download all" reuses `playlist_handler.process_playlist`, so per-track quota applies. API: `/playlists` CRUD, `/playlists/{id}/items` (add, remove, move), `/playlists/{id}/follow`; owner-only changes, private playlists 404 for others.
- **Release alerts:** `release_checker` notifies `followed_artists` rows with `alerts_muted = 0` (`Database.get_followers`); muted artists stay followed. Toggled by `fmute:` / `funmute:` callbacks.
- **Changelog:** pending file + `changelog_entries` for skipped broadcasts.

## Localization

- `locales/*.py` + `messages.py` contextvar; per-user Telegram command menus via `bot_commands.refresh_user_commands`.

## Security notes

- Channel gate (`gates.py`), JWT for API (`api/auth.py`), signed file URLs with path allowlist under `cache/`, `downloads/`, `user_music/`.
- Admin Telegram ID via `ADMIN_ID`; shared checks in `admin_guards.py`.
