# HiiT Radio Bot

A Telegram bot that downloads full-length music tracks from Apple Music, Spotify, and plain-text searches. It resolves metadata from the source link, fetches audio via YouTube/SoundCloud, embeds artwork and lyrics, and delivers MP3 files in chat.

The user interface is in **Persian (Farsi)**. Admin tooling and this documentation are in **English**.

## Features

### Downloads
- **Apple Music links** — metadata from the page; audio via YouTube/SoundCloud matching
- **Spotify track links** — metadata from Spotify API/embed; audio via YouTube/SoundCloud
- **Text search** — song or artist name via iTunes lookup + YouTube/SoundCloud
- **Albums & playlists** — unlimited sequential processing with progress and `/cancel`
- **256 kbps MP3** — conversion via FFmpeg; ID3 tags, embedded artwork (HiiT Radio branding), and optional synced/plain lyrics (LRCLIB, Genius, Musixmatch)

### User experience
- Inline mode — search from any chat (`@YourBot song name`)
- Download history — `/history` with one-tap re-download buttons
- Favorites — ❤️ button after download; browse with `/liked`
- Social proof — each delivered track's caption shows how many users favorited it and how often it was downloaded (`❤️ 12 · ⬇️ 1.3k`), once there is something to show
- Playlists — `/playlists` to create named playlists; ➕ Playlist button under each track; reorder, rename, download all, and share a public link (`t.me/<bot>?start=pl_<token>`) that others can follow. Also in the web app (`/playlists`): create, rename, reorder, remove, public/private, copy share link, follow, per-track download. Limits: free 5 playlists × 50 tracks, premium 50 × 200 (`PLAYLIST_FREE_MAX`, `PLAYLIST_FREE_MAX_TRACKS`, `PLAYLIST_PREMIUM_MAX`, `PLAYLIST_PREMIUM_MAX_TRACKS`)
- Charts — `/top` (`day` / `week` / `all`, songs or artists) from bot download stats, with movement vs. the previous period (▲▼, 🆕 new, 🔁 re-entry) and, on the weekly chart, peak position and weeks on chart; tap an artist to open their page
- Recommendations — “More by artist”, “Similar songs”, and lyrics after each track
- Browse by genre — `/browse` shows Deezer's genres; each opens its current top 10 with per-track download and "Download all" (global genres only — Deezer has no Persian genre)
- New releases — `/new` lists singles, EPs and albums from the last 14 days by artists anyone follows and this week's top chart artists (Deezer), with one-tap album download; refreshed daily in the background
- Discovery — `/discover` personalized picks via LLM from your download history
- Cancel — `/cancel` stops every background job the user has running (downloads, playlists, LLM calls)
- Rate limiting — daily per-tier quotas (free 10, premium 100, unlimited)
- Wrong version? — button under each track lists other versions; the first swap per track doesn't use quota
- Song recognition — send a voice note, video note or video to identify the song
- Follow artists — `/follow` for new-release alerts; `/following` lists them with a 🔔/🔕 toggle per artist, and every alert has a "Mute" button (muting keeps the follow)
- Weekly mix — `/mix` opt-in message with personal picks and new releases from followed artists
- Gift Premium — `/gift` buys a one-time link for a friend with Telegram Stars
- Instant preview — if the full download takes more than a few seconds, a 30s voice note plays while you wait
- Artwork download — button under each track sends the watermarked cover as a JPEG file
- Subscriptions — free 10/day, premium 100/day, unlimited for admins; buy with Telegram Stars or earn +10 via 3 invites
- File cache — repeated requests served from disk without re-downloading

### Access & admin
- **Channel gate** — users must join a required Telegram channel before using the bot
- **VIP log channel** — every request, download event, startup/shutdown, and error logged to a private admin channel
- **SQLite analytics** — users, downloads, cache stats, platform breakdown
- **Admin broadcast** — `/broadcast` with optional confirmation token
- **Optional cookie fallback** — send a `cookies.txt` to the bot as a file; it is validated before replacing the old jar

## Development checks

```bash
.venv/bin/python scripts/check_smoke.py
.venv/bin/python scripts/check_locales.py
```

See [OPERATIONS.md](OPERATIONS.md) for backups, `/syncmenus`, and gate/API options. Architecture overview: [architecture.md](architecture.md).

## Prerequisites

- Python 3.10+
- [FFmpeg](https://ffmpeg.org/) on `PATH`
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- YouTube cookies are **optional**: downloads run without them. See [SETUP_CREDENTIALS.md](SETUP_CREDENTIALS.md) if YouTube blocks your IP

Enable **inline mode** in BotFather if you want inline search.

For private channels (membership gate or VIP logging), add the bot as a **channel administrator**.

## Installation

```bash
git clone <repository-url>
cd hiit-radio-bot

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

Copy the environment template and fill in your values:

```bash
cp .env.example .env
```

## Configuration

All settings live in `.env`. See `.env.example` for the full list.

| Variable | Description |
|----------|-------------|
| `BOT_TOKEN` | Telegram bot token (required) |
| `ADMIN_ID` | Your Telegram user ID (required for admin commands) |
| `REQUIRED_CHANNEL` | Channel users must join (`@username` or numeric ID) |
| `VIP_LOG_CHANNEL_ID` | Private channel ID for admin logs (empty = disabled) |
| `DATABASE_PATH` | SQLite database file (default: `hiit_radio.db`) |
| `CACHE_DIR` / `CACHE_TTL_HOURS` | On-disk download cache |
| `MAX_ACTIVE_JOBS` | Concurrent background jobs allowed per user (default: 3) |
| `PREVIEW_ENABLED` / `PREVIEW_DELAY_SEC` | 30s preview voice note while a full track downloads |
| `QUOTA_TZ` / `FREE_DAILY_LIMIT` / `PREMIUM_DAILY_LIMIT` | Daily download quota timezone and caps |
| `TOPUP_AMOUNT` / `REFERRALS_PER_TOPUP` | Day-pass size and invites needed for a free top-up |
| `STARS_DAYPASS` / `STARS_WEEKLY` / `STARS_MONTHLY` | Telegram Stars prices |
| `TG_*_TIMEOUT` | Telegram API/upload timeouts for slow VPS links |
| `YTDLP_COOKIES_FROM_BROWSER` | Optional fallback, e.g. `chrome` — read live browser cookies |
| `YTDLP_COOKIES` | Optional fallback: path to exported `cookies.txt` |
| `SPOTIFY_CLIENT_ID` / `SPOTIFY_CLIENT_SECRET` | Spotify Web API (metadata only) |
| `LLM_API_BASE` / `LLM_API_KEY` / `LLM_MODEL` | LLM for `/discover` recommendations |
| `DEVELOPER_NAME` / `DEVELOPER_USERNAME` | Developer info shown by `/aboutme` |
| `GENIUS_API_TOKEN` / `MUSIXMATCH_API_KEY` | Optional lyrics providers |

### Credentials

Downloads run without YouTube cookies. Age-restricted and members-only videos need a cookie fallback.

`SPOTIFY_CLIENT_ID` / `SECRET` are optional and only improve metadata on Spotify links; they do not download audio.

Follow **[SETUP_CREDENTIALS.md](SETUP_CREDENTIALS.md)** for step-by-step setup.

Check status anytime (admin):

```text
/creds
```

Or from the shell:

```bash
.venv/bin/python -c "from cred_status import get_credentials_status; print(get_credentials_status()[0])"
```

### VIP log channel ID

As admin, run `/channelid` in the VIP channel (or forward a channel post to the bot) to get the numeric chat ID for `VIP_LOG_CHANNEL_ID`.

## Running the bot

Development:

```bash
source .venv/bin/activate
python main.py
```

### VPS / systemd deployment

On start, the service **bootstraps everything it needs**:

| Phase | What |
|-------|------|
| `ExecStartPre=+…/install-deps.sh --system` (root) | `ffmpeg`, `python3`/`venv`/`pip`, `curl`, `git`, build tools, `psmisc`, … |
| `hiit-radio-stack.sh` → `install-deps.sh --user` | Deno, Node (nvm if needed), `.venv` + `requirements.txt`, `web/` npm |

One-shot install from the project root (rewrites unit paths for this machine/`$USER`, installs deps, enables + restarts):

```bash
# Ensure .env exists first (gitignored)
cp -n .env.example .env   # then edit BOT_TOKEN, etc.

sudo ./scripts/install-systemd.sh
sudo journalctl -u hiit-radio -f
```

Or manually:

```bash
sudo ./scripts/install-deps.sh --system
./scripts/install-deps.sh --user
sudo cp deploy/hiit-radio.service /etc/systemd/system/hiit-radio.service
# edit User=/WorkingDirectory=/paths if needed, then:
sudo systemctl daemon-reload
sudo systemctl enable --now hiit-radio
```

Skip bootstrap in an emergency: `Environment=HIIT_SKIP_DEPS=1` on the unit.

Restart after `.env` or cookie changes: `sudo systemctl restart hiit-radio`.

## Commands

### User commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome message and quick guide |
| `/help` | Usage, inline mode, rate limits |
| `/history` | Recent downloads with re-download buttons |
| `/browse` | Browse Deezer genre charts |
| `/discover` | Personalized song recommendations (LLM + download history) |
| `/premium` | View tier/quota and buy day-pass or premium with Stars |
| `/invite` | Personal invite link (3 verified joins = +10 today) |
| `/liked` | Saved favorites |
| `/new` | New releases from followed and charting artists |
| `/playlists` | Your playlists and the ones you follow |
| `/top` | Charts (`/top artists`, `/top day`, `/top all`; toggle buttons under the chart) |
| `/aboutme` | About the bot and developer (Persian) |
| `/cancel` | Stop any background job |

Send a track link, album/playlist URL, or plain song name as a normal message to download.

### Admin commands

| Command | Description |
|---------|-------------|
| `/stats` | Users, downloads, cache hit rate, top artists/songs |
| `/analytics` | Alias for `/stats` |
| `/report` | Full admin dashboard with inline drill-down menus |
| `/users [page]` | Paginated user list |
| `/user <id>` | User profile, downloads, requests, LLM usage |
| `/export` | Download full database export as JSON |
| `/creds` | YouTube credential readiness report |
| `/cookies` | Optional cookie fallback status; send a `cookies.txt` file to the bot to replace it |
| `/channelid` | Resolve chat ID for VIP log channel setup |
| `/viplogtest` | Test VIP log channel (admin) |
| `/payments [user_id]` | List Telegram Stars payments |
| `/refund <number>` | Refund a Stars payment and remove what it delivered (asks to confirm) |
| `/grant <user_id> <premium\|unlimited> <days>` | Manually activate a subscription |
| `/topup <user_id> [amount]` | Manually add today's download bonus |
| `/broadcast <message>` | Send a message to all known users (confirmation step) |

### External support agent

Submitted error reports still notify the Telegram admin (VIP log, `ADMIN_ID` DM, and `/reports`). If `REPORT_WEBHOOK_URL` is set, the bot also POSTs a JSON `user_error_report` event to that URL without blocking the user. An external agent can list those reports with `GET /admin/agent/reports` and reply with `POST /admin/agent/reports/{report_id}/reply` and body `{"message": "..."}`. Both routes require the `X-Agent-Secret` header to match `AGENT_REPORT_SECRET` (503 when the secret is unset, 401 when it does not match). Replies reuse the in-bot support thread and are wrapped in the reporting user's language.

## Download flow

```text
User message (link / search / playlist)
        │
        ▼
  Channel membership gate
        │
        ▼
  Metadata resolution (Apple / Spotify API or embed / iTunes)
        │
        ▼
  Cache lookup ──hit──► send cached MP3
        │
       miss
        │
        ▼
  YouTube match (yt-dlp, no cookies) ──► SoundCloud fallback
        │
        ▼
  Embed lyrics, write cache, send MP3 + recommendation buttons
```

Users only see simple result messages. Technical details (credential status, backend errors) are written to the VIP log channel, not shown in chat.

## Project structure

| File | Role |
|------|------|
| `main.py` | Bot entry point, handlers, startup/shutdown hooks |
| `metadata.py` | Apple Music, Spotify, iTunes metadata and playlist expansion |
| `downloader.py` | yt-dlp download, FFmpeg conversion, ID3/artwork/lyrics |
| `download_orchestrator.py` | Cache-aware unified download pipeline |
| `cache_manager.py` | Disk cache with TTL and Telegram `file_id` reuse |
| `playlist_handler.py` | Sequential album/playlist downloads |
| `lyrics_service.py` | LRCLIB / Genius / Musixmatch fetch |
| `database.py` | SQLite schema, analytics, download history |
| `user_manager.py` | Users, rate limits, download recording |
| `gates.py` | Required-channel membership check |
| `jobs.py` | Per-user registry of cancellable background work |
| `admin_logger.py` | VIP channel activity logging |
| `progress.py` | Throttled in-chat progress updates |
| `preview.py` | Delayed 30s preview voice notes during slow downloads |
| `entitlements.py` | Daily quotas, tiers, and day-pass bonuses |
| `payments.py` | Telegram Stars invoices and manual grants |
| `referrals.py` | Invite deep-links and top-up rewards |
| `recommendations.py` | Post-download inline keyboard |
| `llm_service.py` | LLM recommendations for `/discover` |
| `reporting.py` | Admin report formatters and pagination keyboards |
| `messages.py` | User-facing Persian copy and `/aboutme` text |
| `cred_status.py` | Credential health report for `/creds` |
| `api/` | FastAPI backend for web + Telegram Mini App |
| `web/` | Next.js Persian RTL frontend (Mini App + browser) |

Runtime directories (gitignored): `downloads/`, `cache/`, `hiit_radio.db`, `cookies.txt`.

## Web app & Telegram Mini App

See **[WEBAPP.md](WEBAPP.md)** for running the API + Next.js UI, BotFather setup, Login Widget domain, and systemd.

Quick start (after `.env` and `web/.env.local`):

```bash
# Terminal 1 — API
.venv/bin/uvicorn api.main:app --reload --port 8000

# Terminal 2 — Web / Mini App UI
cd web && npm run dev
```

## Migrating from users.json

If you have an older `users.json` deployment:

```bash
.venv/bin/python migrate_json_to_sqlite.py
```

## License

MIT
