"""English (en) locale strings for the HiiT Radio bot."""

STRINGS = {
    # --- generic ---
    "unknown": "Unknown",

    # --- platforms ---
    "platform_spotify": "Spotify",
    "platform_apple": "Apple Music",
    "platform_youtube": "YouTube",
    "platform_soundcloud": "SoundCloud",
    "platform_deezer": "Deezer",
    "platform_shazam": "Shazam",
    "platform_cache": "Cache",
    "platform_community": "Community",

    # --- download buttons ---
    "btn_redownload": "🔄 Download again: {label}",
    "btn_download_indexed": "{index}. Download “{label}”",
    "btn_download": "Download “{label}”",

    # --- start / help / about ---
    "start_friend_name": "friend",
    "start_text": (
        "Hi {name}! 🎶\n\n"
        "Welcome to HiiT Radio — the unlimited music download bot!\n\n"
        "Just send a track, album or playlist link "
        "(Spotify · Apple Music · Deezer · Shazam · YouTube · SoundCloud) "
        "or type a song name — I'll take care of the rest.\n\n"
        "Start with the buttons below 👇"
    ),
    # --- slash command menu (Telegram Menu button) ---
    "cmd_start": "Open the main menu",
    "cmd_search": "Search for a track",
    "cmd_artist": "Browse an artist",
    "cmd_follow": "Follow an artist",
    "cmd_following": "Artists you follow",
    "cmd_history": "Download history",
    "cmd_liked": "Your favorites",
    "cmd_top": "Most popular tracks",
    "cmd_discover": "Personal recommendations",
    "cmd_quality": "Audio quality",
    "cmd_premium": "Premium status",
    "cmd_invite": "Invite a friend",
    "cmd_submit": "Submit your own track",
    "cmd_uploads": "Your submitted tracks",
    "cmd_support": "Contact support",
    "cmd_lang": "Change language",
    "cmd_help": "How to use the bot",
    "cmd_aboutme": "About HiiT Radio",
    "cmd_stop": "Cancel current download",
    "cmd_admin": "Admin panel",
    "cmd_stats": "Bot statistics",
    "cmd_report": "Usage dashboard",
    "cmd_reports": "User failure reports",
    "cmd_users": "List users",
    "cmd_user": "User details",
    "cmd_export": "Export database",
    "cmd_cookies": "YouTube cookies status",
    "cmd_creds": "Credentials status",
    "cmd_broadcast": "Message all users",
    "cmd_grant": "Grant premium days",
    "cmd_topup": "Add download quota",
    "cmd_supportend": "End support session",

    "help_text": (
        "How do I use this?\n\n"
        "1. Send a track, album or playlist link\n"
        "   (Spotify · Apple Music · Deezer · Shazam · YouTube · SoundCloud)\n"
        "2. Or type a song and artist name\n"
        "3. Use the buttons below for search, artists, quality, and more\n"
        "4. Or inline: {bot_inline} song name — in any chat\n\n"
        "Free daily limit: 10 downloads (premium: {premium_daily_limit}).\n"
        "Send /stop anytime to halt a download in progress."
    ),
    "aboutme_text": (
        "🎙 About HiiT Radio\n"
        "\n"
        "I'm {developer_name}, and I built this bot to make downloading music easier.\n"
        "\n"
        "📻 Channel: {channel}{developer_line}\n"
        "\n"
        "What can it do?\n"
        "• Spotify / Apple / Deezer / Shazam / YouTube / SoundCloud links\n"
        "• Search and browse artists from the menu buttons\n"
        "• Set audio quality from the menu\n"
        "• Personal recommendations from Discover\n"
        "\n"
        "Got an idea or found a bug? Send me a message — I'd love to hear it 😊"
    ),
    "aboutme_developer_line": "\n💬 Developer: {username}",

    # --- history ---
    "history_empty": "You haven't downloaded anything yet — send a track and it'll show up here 🎧",
    "history_header": "📜 Your recent downloads:\n",

    # --- discover ---
    "discover_empty_history": (
        "For personal recommendations, download a few tracks first — then hit /discover 🎧"
    ),
    "discover_not_configured": (
        "Smart recommendations aren't available right now.\nPlease try again soon."
    ),
    "discover_preparing": "⏳ Putting together some recommendations...",
    "discover_llm_phase": "Thinking about your taste...",
    "discover_resolve_phase": "Finding the tracks ({done}/{total})...",
    "discover_llm_error": "I couldn't come up with recommendations right now — try again in a bit 🙏",
    "discover_no_results": "No fresh recommendations for now — try again later.",
    "discover_header": "🎧 Picked for you:\n",

    # --- cancel / jobs ---
    "cancel_ok": "⏹ Stop request received — the current job will stop shortly.",
    "cancel_ok_many": "⏹ Stop request received for {count} jobs — they'll stop shortly.",
    "cancel_no_job": "You don't have any active job running right now.",
    "too_many_jobs": (
        "You can't run more than {limit} jobs at the same time.\n"
        "Wait for them to finish or stop one with /stop."
    ),
    "download_cancelled": "Stopped.",
    "work_cancelled": "Job cancelled.",

    # --- preview ---
    "preview_caption": "🎧 30-second preview",
    "preview_caption_title": "🎧 30-second preview\n{title}",
    "preview_caption_full": "🎧 30-second preview\n{title} — {artist}",

    # --- quota / tiers ---
    "rate_limit": "You've hit the download limit for now — come back in {minutes} minutes 🙏",
    "tier_free": "Free",
    "tier_premium": "Premium",
    "tier_unlimited": "Unlimited",
    "quota_exceeded": (
        "You've reached today's download limit ({used}/{limit}) — plan: {tier}.\n"
        "You can raise today's limit with Telegram Stars, "
        "get premium, or invite 3 friends."
    ),

    # --- premium status ---
    "premium_status_title": "⭐ Subscription status",
    "premium_plan": "Plan: {tier}",
    "premium_expires": "Expires: {expires}",
    "premium_limit_unlimited": "Today's limit: unlimited",
    "premium_limit_today": "Downloads today: {used}/{limit}",
    "premium_day": "Date: {day}",
    "premium_footer": (
        "Day pass: +{topup} downloads | Weekly/monthly premium: {premium_daily} per day"
    ),

    # --- invite / referral ---
    "invite_status": (
        "🎁 Invite a friend\n"
        "Progress: {toward}/{needed} (total confirmed: {credited})\n"
        "Waiting for channel join: {pending}\n\n"
        "For every 3 new friends who join through your link and subscribe to the channel, "
        "you get +{topup} downloads today.\n\n"
        "Invite link:\n{link}"
    ),
    "referral_topup_granted": (
        "🎉 Three invites completed — +{amount} downloads were added to your account today.\n"
        "Check your next milestone with /invite."
    ),

    # --- payments ---
    "payment_failed": "The payment didn't go through — try again from /premium.",
    "payment_already_processed": "This payment has already been applied.",
    "payment_bonus_ok": "✅ +{amount} downloads activated for today ({day}).",
    "payment_premium_ok": "✅ Your {tier} subscription is active until {expires}.",
    "btn_buy_daypass": "🔓 +{amount} downloads today — {stars}⭐",
    "btn_buy_weekly": "⭐ 7-day premium — {stars}⭐",
    "btn_buy_monthly": "⭐ 30-day premium — {stars}⭐",
    "btn_invite": "🎁 Invite a friend",

    # --- admin grants ---
    "grant_ok": "✅ User {user_id}: {tier} until {expires}",
    "topup_ok": "✅ User {user_id}: +{amount} for {day}",
    "grant_user_notice": (
        "🎁 You received {days} days of {tier}, active until {expires}.\n"
        "Send a song whenever you like."
    ),
    "topup_user_notice": (
        "🎁 +{amount} extra downloads were added to your account for today ({day})."
    ),
    "grant_notify_failed": (
        "⚠️ Could not message the user — they may need to tap Start on the bot first."
    ),

    # --- download flow ---
    "searching": "⏳ Looking for your track...",
    "downloading": "⏳ Downloading...",
    "metadata_not_found": "Nothing found — send the link or song name again 🙏",
    "not_music_query": "That doesn't look like a song name — send a music link or “artist - track”",
    "collection_not_found": (
        "I couldn't recognise this album or playlist — check the link and send it again."
    ),
    "send_failed": "I couldn't send the track — please try again 🙏",
    "download_not_found": "No full version found — searching under a different name might help.",
    "download_not_available": (
        "This track isn't on our sources yet. If you have a YouTube or SoundCloud link, send it directly."
    ),
    "download_fail_network": "Connection problem — please try again in a minute.",
    "download_fail_bot_check": (
        "The download failed right now — try again in a bit or send a different name."
    ),
    "download_fail_timeout": "The download took too long and was cut off — please try again 🙏",
    "download_fail_invalid": "The file didn't download properly — try another link or name.",
    "record_not_found": "This item wasn't found in your history.",
    "songs_not_found": "No tracks found — try a different name.",

    # --- similar ---
    "similar_preparing": "⏳ Looking for similar tracks...",
    "similar_llm_phase": "Finding similar tracks...",
    "similar_resolve_phase": "Preparing the list ({done}/{total})...",
    "similar_header": "🎧 Similar to “{title}”:\n",
    "similar_header_with_artist": "🎧 Similar to “{title} — {artist}”:\n",
    "similar_not_found": "No similar tracks found — try again later.",
    "nearby_header": "🎧 Close to “{title}” — pick one:\n",
    "nearby_header_with_artist": "🎧 Close to “{title} — {artist}” — pick one:\n",

    # --- favorites ---
    "liked_empty": "You haven't added anything to your favorites yet ❤️",
    "liked_header": "❤️ Your favorites:\n",
    "favorite_added": "Added to favorites: {title}",
    "favorite_removed": "Removed from favorites: {title}",
    "favorite_missing": "This track wasn't found for favoriting.",

    # --- top ---
    "top_header": "🏆 Most popular ({period}):\n",
    "top_empty": "No stats for this period yet.",
    "top_artists_header": "🎤 Top artists ({period}):\n",
    "chart_stats": "· peak #{peak} · {weeks} wks",
    "chart_legend": "▲▼ change vs. the previous period · 🆕 new entry",
    "chart_tab_songs": "🎵 Songs",
    "chart_tab_artists": "🎤 Artists",
    "top_period_day": "24 hours",
    "top_period_week": "week",
    "top_period_all": "all time",
    "cmd_new": "New releases",
    "menu_new_releases": "🆕 New releases",
    "new_releases_header": "🆕 New releases (last {days} days) from artists people follow and this week's top artists:",
    "new_releases_loading": "⏳ Collecting new releases… try /new again in a minute.",
    "new_releases_empty": "No new releases in the last {days} days from followed or top artists. Follow artists with /follow to see theirs here.",

    # --- lyrics / artwork ---
    "lyrics_not_found": "No lyrics found for this track.",
    "lyrics_header": "📝 {title}\n\n",
    "lyrics_header_with_artist": "📝 {title} — {artist}\n\n",
    "artwork_not_found": "No artwork found for this track.",
    "artwork_sending": "Preparing the artwork...",

    # --- picks / inline ---
    "pick_expired": "This selection has expired — please search again.",
    "pick_expired_short": "This selection has expired — please try again.",
    "more_by_artist": "🎵 More tracks by {artist}:\n",
    "inline_description": "{artist} — tap to download",

    # --- channel gate ---
    "gate_denied": (
        "To use the bot, please join the @{channel} channel first 🙏\n\n"
        "https://t.me/{channel}\n\n"
        "Once you've joined, try again."
    ),
    "gate_alert": "Join the channel first.",

    # --- playlists ---
    "playlist_empty": "No tracks found in this collection.",
    "playlist_default_name": "Playlist",
    "playlist_start": (
        "📋 Starting download: {name}\n"
        "Tracks: {total}\n\n"
        "/stop to cancel the current job"
    ),
    "playlist_capped": (
        "This playlist has {original} tracks. I'll send the first {limit}."
    ),
    "playlist_cancelled": "Stopped. Sent: {sent}/{total}",
    "playlist_rate_limited": "Rate limited ({minutes} minutes). Sent: {sent}/{total}",
    "playlist_summary": "Sent: {sent}/{total}",
    "playlist_summary_failed": "Sent: {sent}/{total} | Failed: {failed}",
    "playlist_zip_sending": "📦 Building the ZIP ({count} tracks) — {name}...",
    "playlist_zip_caption": "📦 {name} — {count} tracks",

    # --- progress ---
    "progress_update": "📥 {label} {bar} {pct}%{counter}{detail_line}{eta_line}",
    "progress_counter": " — track {current} of {total}",
    "progress_eta": "\n⏳ about {m}:{s:02d}",
    "progress_done": "✅ {label} finished.",
    "progress_done_with_summary": "✅ {label} finished.\n{summary}",
    "progress_fail": "❌ {label} failed.",
    "progress_fail_with_reason": "❌ {label} failed.\n{reason}",
    "progress_label_track": "Track",
    "progress_label_download": "Downloading",
    "progress_label_playlist": "Playlist",
    "progress_label_similar": "Similar",
    "progress_label_lyrics": "Lyrics",
    "progress_label_discover": "Discover",
    "progress_searching": "Searching...",
    "progress_searching_n": "Searching ({current}/{total})...",
    "progress_downloading": "Downloading...",
    "progress_downloading_audio": "Downloading audio...",
    "progress_preparing_link": "Preparing download link...",
    "progress_starting_download": "Starting download...",
    "progress_tagging": "Tagging and cover art...",
    "progress_sending": "Sending to Telegram...",
    "progress_ready": "Ready",
    "progress_cache_fast": "Sending quickly from cache...",
    "progress_ready_send": "Ready to send to Telegram...",
    "progress_search_download": "Searching and downloading...",
    "progress_preparing": "Preparing...",
    "progress_fetching_lyrics": "Fetching lyrics...",

    # --- error reporting ---
    "error_report_button": "📩 Report to support",
    "error_retry_button": "🔄 Try again",
    "error_retrying": "🔄 Trying again...",
    "error_retry_unavailable": (
        "This error can't be retried — send the link or song name again."
    ),
    "error_report_sent": "\n\n✅ Your report was sent. Thanks!",
    "error_report_already_sent": "This error has already been reported.",
    "error_report_rate_limited": "Report limit reached — try again tomorrow.",

    # --- support chat ---
    "support_admin_prompt": (
        "Reply mode active — report #{report_id} (user {user_id})\n"
        "Any message you send goes straight to the user.\n"
        "End the conversation: /supportend"
    ),
    "support_user_message": (
        "📩 Message from HiiT Radio support\n\n"
        "{admin_text}\n\n"
        "To reply: /support your message"
    ),
    "support_user_opened": (
        "Support got in touch about your error report.\n"
        "Use /support to reply — all other messages still work for downloading music."
    ),
    "support_user_closed": (
        "The support conversation has ended. If you still have trouble, send another report."
    ),
    "support_no_thread": (
        "You don't have an active support conversation.\n"
        "First use the “📩 Report to support” button on an error message; "
        "once support replies you can send messages with /support."
    ),
    "support_usage": (
        "Usage: /support your message\n"
        "It only works once support has replied to your error report."
    ),
    "support_admin_usage": (
        "You are an admin.\n"
        "• Hit “Reply” on an error report, then any text message goes to the user\n"
        "• End: /supportend"
    ),
    "support_empty_message": "Empty message — write some text after /support.",
    "support_sent_admin": "✅ Message sent to user {user_id}.",
    "support_sent_user": "✅ Your message reached support.",
    "support_forward_to_admin": (
        "💬 User reply ({user_label}) — report #{report_id}\n\n{text}"
    ),
    "support_send_failed_blocked": "Send failed — the user has blocked the bot.",
    "support_send_failed": "Send failed — try again later.",
    "support_thread_ended_admin": "Conversation #{thread_id} closed.",
    "support_thread_ended_no_open": "There is no open conversation.",
    "support_reply_button": "💬 Reply to user",
    "support_end_button": "⏹ End conversation",
    "support_report_not_found": "Report not found or not submitted yet.",

    # --- cookies (admin) ---
    "cookies_status_title": "🍪 YouTube cookie status",
    "cookies_state_ok": "healthy",
    "cookies_state_bad": "unhealthy",
    "cookies_status_state": "Status: {state}",
    "cookies_status_detail": "Details: {detail}",
    "cookies_status_path": "Path: {path}",
    "cookies_status_updated": "Last update: {updated}",
    "cookies_status_footer": (
        "To update, send the cookies.txt file here as a document "
        "(Netscape export from a browser logged into youtube.com)."
    ),
    "cookies_accepted": "✅ cookies.txt updated.\nDetails: {detail}",
    "cookies_accepted_backup": "\nThe previous version was saved to cookies.txt.bak.",
    "cookies_rejected": (
        "❌ This cookie file isn't valid and wasn't saved.\n"
        "Details: {detail}\n\n"
        "Export it again in Netscape format while logged into youtube.com."
    ),
    "cookies_too_large": "❌ The file is too large (over {limit_kb} KB).",

    # --- track action buttons ---
    "btn_more_by_artist": "More tracks",
    "btn_similar": "Similar tracks",
    "btn_lyrics": "Lyrics",
    "btn_artwork": "🖼 Artwork",
    "btn_report_track": "⚠️ Report issue",
    "track_report_sent": "✅ Thanks — your report was sent to support.",
    "track_report_user_message": "User reported this track (wrong song / mismatch / other issue).",
    "btn_favorite_add": "❤️ Favorite",
    "btn_favorite_remove": "💔 Remove favorite",

    # --- search ---
    "prompt_search": "🔍 Send a song or artist name to search:",
    "prompt_artist": "🎙 Send the artist name:",
    "prompt_follow": "🔔 Send the artist name to follow:",
    "prompt_support": "💬 Write your message for support:",
    "prompt_cancelled": "⏹ Input cancelled.",
    "search_usage": "Usage:\n/search song or artist name",
    "search_empty": "Nothing found — try a different phrase.",
    "search_header": "🔍 Search results for “{query}”:",
    "search_hit_line": "{index}. [{kind}] {name}{sub}",
    "search_kind_track": "Track",
    "search_kind_album": "Album",
    "search_kind_playlist": "Playlist",
    "search_kind_artist": "Artist",

    # --- artist ---
    "artist_usage": "Usage:\n/artist artist name",
    "artist_not_found": "Artist “{name}” not found.",
    "artist_header": "🎤 {name}",
    "artist_top_header": "Top tracks:",
    "artist_albums_header": "Albums:",

    # --- quality ---
    "quality_hint_128": "Small files — good for tight storage",
    "quality_hint_192": "Balanced — good quality",
    "quality_hint_256": "Bot default",
    "quality_hint_320": "Best MP3",
    "quality_hint_original": "No conversion — the source file as is",
    "quality_status_kbps": "🎚 Current quality: {value} kbps",
    "quality_status_original": "🎚 Current quality: original (no conversion)",
    "quality_status_footer": "Tap one of the buttons below.",
    "quality_set_kbps": "✅ Quality set to {value} kbps.",
    "quality_set_original": "✅ Quality set to original (no conversion).",
    "quality_invalid": "Invalid quality. Options: 128 · 192 · 256 · 320 · original",

    # --- artist follow ---
    "follow_success": "✅ Now following “{artist}” — I'll let you know when a new album drops!",
    "unfollow_success": "🔕 Unfollowed “{artist}”.",
    "already_following": "You already follow “{artist}”.",
    "not_following": "You aren't following any artists yet — tap Follow artist to start!",
    "following_header": "🎙 Artists you follow:",
    "following_alerts_legend": "🔔 new-release alerts on · 🔕 muted (you still follow them)",
    "artist_alerts_muted": "🔕 New-release alerts for {name} are muted. You still follow them; turn alerts back on in /following.",
    "artist_alerts_unmuted": "🔔 New-release alerts for {name} are on again.",
    "btn_mute_artist_alerts": "🔕 Mute alerts for this artist",
    "follow_usage": "Usage:\n/follow artist name",
    "btn_follow": "🔔 Follow {artist}",
    "btn_unfollow": "🔕 Unfollow {artist}",
    "new_release_notification": (
        "🔔 New release!\n"
        "\n"
        "🎤 {artist}\n"
        "💿 {album}{date_line}\n"
        "\n"
        "Tap the button below to download the album 👇"
    ),
    "new_release_date_line": "\n📅 {date}",

    # --- main menu ---
    "menu_follow": "🔔 Follow artist",
    "menu_support": "💬 Support",
    "menu_search": "🔎 Search a track",
    "menu_artist": "🎙 Browse artist",
    "menu_quality": "🎛 Audio quality",
    "cmd_browse": "Browse by genre",
    "menu_browse": "🎼 Genres",
    "browse_header": "🎼 Pick a genre to see its top tracks right now (Deezer charts):",
    "browse_btn_genres": "⬅️ Genres",
    "browse_empty": "Couldn't load the {genre} chart right now. Try again later.",
    "browse_genre_header": "🎼 {genre} — top tracks",
    "browse_btn_all": "⬇️ Download all {count}",
    "menu_help": "📚 Full guide",
    "menu_history": "🕐 Download history",
    "menu_liked": "💖 Favorites",
    "cmd_playlists": "Your playlists",
    "menu_playlists": "🎶 Playlists",
    "btn_add_playlist": "➕ Playlist",
    "upl_empty": "You have no playlists yet. Create one, then add songs with the ➕ Playlist button under any track.",
    "upl_header": "🎶 Your playlists ({count}/{max})",
    "upl_btn_new": "➕ New playlist",
    "upl_view_header": "🎶 {name}\n{count} tracks · {visibility}",
    "upl_public": "public",
    "upl_private": "private",
    "upl_followers": "⭐ {count} followers",
    "upl_no_tracks": "No tracks yet. Add songs with the ➕ Playlist button under any track.",
    "upl_page": "Page {page}/{pages}",
    "upl_btn_download": "⬇️ Download all",
    "upl_btn_edit": "↕️ Edit tracks",
    "upl_btn_rename": "✏️ Rename",
    "upl_btn_make_private": "🔒 Make private",
    "upl_btn_make_public": "🌐 Make public",
    "upl_btn_share": "🔗 Share",
    "upl_btn_delete": "🗑 Delete",
    "upl_btn_unfollow": "Unfollow",
    "upl_btn_follow": "⭐ Follow",
    "upl_btn_all": "⬅️ All playlists",
    "upl_btn_remove": "✖️ Remove",
    "upl_btn_done": "✅ Done",
    "upl_edit_header": "↕️ Editing {name}: move tracks with ⬆️ ⬇️ or remove them.",
    "upl_pick": "Add this track to which playlist?",
    "upl_not_found": "Playlist not found, or it is private.",
    "upl_name_empty": "The name can't be empty. Send a name for the playlist.",
    "upl_limit_playlists": "You've reached your limit of {max} playlists. Delete one, or get Premium for more.",
    "upl_track_expired": "This track button expired. Open the track again and retry.",
    "upl_track_exists": "Already in {name}.",
    "upl_limit_tracks": "This playlist is full ({max} tracks). Premium raises the limit.",
    "upl_track_added": "✅ Added {title} to {name}.",
    "upl_renamed": "✅ Renamed.",
    "upl_created": "✅ Created {name}.",
    "upl_ask_name": "Send a name for the new playlist.",
    "upl_ask_rename": "Send a new name for {name}.",
    "upl_share": "🔗 {name} is now public. Anyone with this link can open and follow it:\n{link}",
    "upl_btn_delete_yes": "🗑 Yes, delete",
    "upl_btn_delete_no": "Cancel",
    "upl_delete_confirm": "Delete {name}? This can't be undone.",
    "upl_deleted": "🗑 Deleted {name}.",
    "menu_top": "🔥 Most popular",
    "menu_discover": "🎯 For you",
    "menu_following": "🔔 My artists",
    "menu_invite": "🎁 Invite a friend",
    "menu_premium": "💠 Premium",
    "menu_aboutme": "🤖 About the bot",
    "menu_cancel": "⛔ Cancel current job",
    "btn_stop": "⏹ Stop",
    "btn_stop_ack": "Stopping…",
    "menu_back": "🔙 Back to menu",
    "menu_lang": "🌐 Language",
    "menu_admin": "🛠 Admin",
    "menu_admin_back": "🔙 Admin panel",
    "admin_menu_text": "🛠 Admin panel — pick a tool:",
    "admin_stats": "📊 Stats",
    "admin_report": "📈 Dashboard",
    "admin_reports": "📋 User reports",
    "admin_users": "👥 Users",
    "admin_creds": "🔑 Credentials",
    "admin_cookies": "🍪 Cookies",
    "admin_export": "📤 Export",
    "admin_viplog": "🧪 VIP log",
    "admin_broadcast": "📣 Broadcast",
    "admin_changelog": "✨ Changelog",
    "admin_channelid": "🆔 Channel ID",
    "admin_grant": "➕ Grant",
    "admin_topup": "💰 Top-up",
    "admin_user_music": "🎵 User music",
    "menu_submit_music": "📤 Submit music",
    "menu_my_submissions": "📋 My uploads",
    "admin_broadcast_usage": "Usage: /broadcast <message>",
    "admin_grant_usage": "Usage: /grant <user_id> <premium|unlimited> <days>",
    "admin_topup_usage": "Usage: /topup <user_id> [amount]",
    "admin_channelid_usage": (
        "Forward a VIP channel post here (keep sender name),\n"
        "or send /channelid inside that channel."
    ),
    "awiz_cancel": "❌ Cancel",
    "awiz_confirm": "✅ Confirm",
    "awiz_cancelled": "Cancelled.",
    "awiz_invalid_user": "That doesn’t look like a user ID. Send a numeric ID, @username, or pick someone below.",
    "awiz_pick_user": "Who should this apply to?\nSend a user ID or @username, or tap a recent user.",
    "awiz_grant_tier": "Grant for {user} — which plan?",
    "awiz_tier_premium": "⭐ Premium",
    "awiz_tier_unlimited": "♾ Unlimited",
    "awiz_grant_days": "{user} → {tier}\nHow many days?",
    "awiz_days_7": "7 days",
    "awiz_days_30": "30 days",
    "awiz_days_90": "90 days",
    "awiz_days_custom": "Custom…",
    "awiz_grant_days_custom": "Send the number of days (e.g. 14).",
    "awiz_grant_confirm": "Grant {tier} to {user} for {days} days?",
    "awiz_topup_amount": "Top-up for {user} — how many extra downloads?",
    "awiz_amt_default": "Default ({amount})",
    "awiz_amt_custom": "Custom…",
    "awiz_topup_amount_custom": "Send the number of extra downloads.",
    "awiz_topup_confirm": "Add +{amount} downloads today for {user}?",
    "awiz_broadcast_ask": "Send the broadcast text in the next message.",
    "awiz_broadcast_empty": "Message was empty — send the text to broadcast.",
    "awiz_broadcast_confirm": "Send this to {count} users?\n\n{preview}",
    "awiz_broadcast_done": "Broadcast finished: sent={sent}, failed={failed}",
    "awiz_viplog_ask": "VIP log status:\n\n{status}\n\nSend a test message to the VIP channel?",
    "awiz_viplog_send": "🧪 Send test",
    "awiz_reports_ask": "User reports — browse the list, or send a report ID.",
    "awiz_reports_list": "📋 Browse list",
    "awiz_reports_id": "🔎 Enter ID",
    "awiz_reports_ask_id": "Send the report ID (number).",
    "awiz_reports_bad_id": "That isn’t a valid report ID. Send a number, or go back.",
    "awiz_user_ask": "Send a user ID or @username, or tap a recent user.",
    "awiz_channelid_ask": (
        "Forward a post from the VIP channel here (keep the sender name).\n"
        "Or send /channelid inside that channel."
    ),
    "awiz_channelid_need_forward": "I need a forwarded channel post. Forward one here, or cancel.",
    "awiz_export_ask": "Export the full database as JSON?",
    "awiz_export_go": "📤 Export now",

    # --- changelog broadcast ---
    "changelog_header": "✨ What’s new in HiiT Radio",
    "changelog_admin_prompt": (
        "Pending changelog notes were found after restart.\n"
        "Edit the notes if needed, then Send — you’ll get one preview card per language "
        "to review, edit, regenerate, or send separately. Or Skip to archive without sending."
    ),
    "changelog_admin_preview": "Notes preview:\n{preview}",
    "changelog_btn_send": "✅ Send changelog",
    "changelog_btn_edit": "✏️ Edit notes",
    "changelog_btn_skip": "⏭ Skip",
    "changelog_btn_regenerate": "🔄 Regenerate",
    "changelog_review_started": "Review each language below. Send, Skip, Edit, or Regenerate per language.",
    "changelog_lang_card": "{lang_name} ({count} users)\n\n{header}\n\n{body}",
    "changelog_lang_sent": "✅ Sent: {sent} ok, {failed} failed.",
    "changelog_lang_skipped": "⏭ Skipped for {lang_name}.",
    "changelog_lang_regenerating": "⏳ Regenerating {lang_name}…",
    "changelog_lang_edit_prompt": "Send the {lang_name} changelog message in your next reply.",
    "changelog_lang_edit_saved": "✅ {lang_name} text updated.",
    "changelog_lang_edit_empty": "Empty message — send the {lang_name} changelog text.",
    "changelog_lang_llm_failed": "Could not generate text for {lang_name}. Tap Regenerate or edit manually.",
    "changelog_all_done": (
        "All languages handled. Sent: {sent_langs}, skipped: {skipped_langs}. "
        "User messages: {sent} ok, {failed} failed."
    ),
    "changelog_edit_prompt": (
        "Send the updated changelog notes in your next message.\n"
        "English is fine — the LLM will localize for each user.\n"
        "Your message replaces the pending notes entirely."
    ),
    "changelog_edit_saved": "✅ Pending notes updated. Review and Send, Edit again, or Skip.",
    "changelog_edit_empty": "Empty message — send the notes text to replace the pending changelog.",
    "changelog_edit_failed": "Could not save the pending notes. Try again.",
    "changelog_generating": "⏳ Generating localized changelogs…",
    "changelog_done": "Changelog broadcast finished: sent={sent}, failed={failed}",
    "changelog_skipped": "Changelog skipped. Pending notes were archived.",
    "changelog_empty": "No pending changelog notes.",
    "changelog_llm_unavailable": (
        "Pending changelog notes exist, but the LLM is not configured.\n"
        "Set LLM_API_KEY / LLM_API_BASE, then restart — or skip to archive the notes."
    ),
    "changelog_llm_failed": (
        "Could not generate the changelog with the LLM. Pending notes were left in place."
    ),
    "changelog_busy": "A changelog broadcast is already running.",
    "changelog_forbidden": "Only the admin can use this.",
    "changelog_btn_manual_new": "✍️ Write new changelog",
    "changelog_btn_skipped_list": "⏭ Skipped changelogs ({count})",
    "changelog_skipped_header": "Skipped changelogs ({count}) — page {page}/{pages}",
    "changelog_skipped_empty": "No skipped changelogs.",
    "changelog_skipped_line": "#{id} · {date} · {langs} · {preview}",
    "changelog_skipped_detail": "Skipped changelog #{id}\nDate: {date}\nStatus: {status}\nLanguages: {langs}\n\n{notes}",
    "changelog_btn_summarize_all": "🧠 Summarize all ({count})",
    "changelog_summarizing": "⏳ Summarizing {count} changelogs with the LLM…",
    "changelog_summary_ready": "🧠 Combined summary of {count} changelogs:\n\n{notes}\n\nTap Review & send to localize it per language. Once any language is sent, the merged changelogs are marked as sent.",
    "changelog_btn_summary_send": "📣 Review & send",
    "changelog_summary_failed": "Could not summarize the changelogs with the LLM. Nothing was changed.",
    "changelog_summary_expired": "This summary expired. Open the skipped list and summarize again.",
    "changelog_btn_skipped_send": "📣 Broadcast",
    "changelog_btn_skipped_delete": "🗑 Delete",
    "changelog_btn_skipped_back": "⬅️ Back",
    "changelog_skipped_deleted": "Skipped changelog deleted.",
    "changelog_skipped_not_found": "Skipped changelog not found.",
    "changelog_skipped_langs_all": "all languages",
    "changelog_skipped_status_skipped": "skipped",
    "changelog_skipped_status_partial": "partially sent",
    "changelog_skipped_reminder": "📌 You have {count} skipped changelog(s). Open Admin → Changelog to broadcast them.",
    "changelog_manual_intro": (
        "No pending notes in CHANGELOG_PENDING.md.\n"
        "Tap Write new changelog, or append notes in the repo file and restart."
    ),
    "changelog_manual_prompt": (
        "Send the changelog notes in your next message.\n"
        "English is fine — the LLM will localize per user language.\n"
        "You’ll review one card per language before anything is sent."
    ),
    "changelog_manual_empty": "Empty message — send the changelog notes text.",
    "changelog_pending_admin_header": "Pending changelog (from CHANGELOG_PENDING.md):",

    # --- user music submissions ---
    "usub_prompt_audio": "Send an audio file or MP3 document for your track.",
    "usub_prompt_title": "Track title?",
    "usub_prompt_artist": "Artist name?",
    "usub_prompt_genre": "Pick a genre:",
    "usub_prompt_genre_other": "Type the genre:",
    "usub_prompt_artwork": "Send cover art (photo or image file).",
    "usub_submitted": "✅ Submitted for review: {title} — {artist}",
    "usub_quota_max_pending": "You already have 3 tracks waiting for review. Withdraw one or wait for admin.",
    "usub_quota_daily": "You can submit up to 3 tracks per day. Try again tomorrow.",
    "usub_bad_audio": "Couldn’t use that file. Send MP3 or another audio format.",
    "usub_audio_too_large": "File is too large (max {max_mb} MB).",
    "usub_bad_artwork": "Send a photo or image for the cover.",
    "usub_title_invalid": "Title must be 1–200 characters.",
    "usub_artist_invalid": "Artist must be 1–200 characters.",
    "usub_genre_invalid": "Genre must be 1–80 characters.",
    "usub_session_expired": "Upload session expired — start again from the menu.",
    "usub_meta_confirm": "Add this track to the library?\n🎵 {title}\n👤 {artist}",
    "usub_btn_meta_ok": "✅ Looks right",
    "usub_btn_meta_edit": "✏️ Edit details",
    "usub_btn_use_file_cover": "🖼 Use the file's cover",
    "usub_not_found": "Submission not found.",
    "usub_withdrawn": "Withdrawn — it won’t be reviewed.",
    "usub_no_artwork": "No artwork on file.",
    "usub_my_header": "📋 Your submitted tracks",
    "usub_my_empty": "Nothing here yet.",
    "usub_my_line": "• {title} — {artist} ({status})",
    "usub_detail": (
        "🎵 {title}\n"
        "👤 {artist}\n"
        "🎼 {genre}\n"
        "📌 {status}"
    ),
    "usub_btn_submit": "📤 Submit another",
    "usub_btn_my_list": "📋 My uploads",
    "usub_btn_withdraw": "🗑 Withdraw",
    "usub_status_pending": "Pending review",
    "usub_status_approved": "Approved",
    "usub_status_rejected": "Rejected",
    "usub_status_withdrawn": "Withdrawn",
    "usub_genre_pop": "Pop",
    "usub_genre_rock": "Rock",
    "usub_genre_hiphop": "Hip-Hop",
    "usub_genre_electronic": "Electronic",
    "usub_genre_classical": "Classical",
    "usub_genre_jazz": "Jazz",
    "usub_genre_folk": "Folk",
    "usub_genre_metal": "Metal",
    "usub_genre_rnb": "R&B",
    "usub_genre_other": "Other",
    "usub_admin_new": (
        "🎵 New community submission #{id}\n"
        "{title} — {artist}\n"
        "From {user_id} {username}"
    ),
    "usub_admin_review": "Review",
    "usub_admin_queue_header": "Pending user music ({count})",
    "usub_admin_queue_empty": "Queue is empty.",
    "usub_admin_queue_line": "#{id} {title} — {artist} ({user})",
    "usub_admin_detail": (
        "Submission #{id}\n"
        "{title} — {artist}\n"
        "Genre: {genre}\n"
        "Status: {status}\n"
        "User: {user_id} ({username})"
    ),
    "usub_admin_listen": "▶️ Listen",
    "usub_admin_artwork": "🖼 Cover",
    "usub_admin_approve": "✅ Approve",
    "usub_admin_reject": "❌ Reject",
    "usub_admin_back_queue": "📋 Queue",
    "usub_admin_approved_ok": "Approved #{id} — live in search.",
    "usub_admin_reject_prompt": "Pick a reason or send a short message:",
    "usub_admin_rejected_ok": "Rejected #{id}.",
    "usub_reject_low_quality": "Low quality",
    "usub_reject_rights": "Rights / copyright",
    "usub_reject_metadata": "Wrong metadata",
    "usub_approved_user": "✅ Your track “{title}” was approved — everyone can search and download it.",
    "usub_approved_user_bonus": (
        "✅ Your track “{title}” was approved.\n"
        "+{bonus} extra downloads for today ({used}/{limit})."
    ),
    "usub_rejected_user": "Your submission “{title}” was not approved.\nReason: {reason}",

    # --- language selection ---
    "lang_choose": "🌐 Choose the bot language:",
    "lang_set": "✅ Language set to {lang_name}.",
    "lang_name_fa": "فارسی",
    "lang_name_en": "English",
    "lang_name_fr": "Français",
    "lang_name_es": "Español",
    "lang_name_ru": "Русский",
    "lang_name_it": "Italiano",

    # --- admin ops (credentials, stats, VIP setup) ---
    'cmd_mix': 'Weekly personal mix',
    'cmd_gift': 'Gift Premium to a friend',
    'cmd_terms': 'Terms and refunds',
    'cmd_paysupport': 'Help with a payment',
    'cmd_payments': 'List Stars payments',
    'cmd_refund': 'Refund a Stars payment',
    'menu_mix': '🎧 Weekly mix',
    'menu_gift': '🎁 Gift Premium',
    'help_new_features': "New:\n• Send a voice note or video and I'll name the song\n• /mix — a personal mix every week\n• /gift — give Premium to a friend\n• “Wrong version?” under any track shows other versions",
    'btn_wrong_version': '🔀 Wrong version?',
    'alt_searching': 'Looking for other versions…',
    'alt_header': 'Other versions of “{title}”. Pick one. Your first replacement is free.',
    'alt_none': "I couldn't find another version of this track.",
    'recog_working': '🎧 Listening…',
    'recog_found': '🎵 This sounds like:\n{title} — {artist}',
    'recog_not_found': "I couldn't recognize a song in this clip. Try 10–20 seconds with less background noise.",
    'recog_too_large': 'This file is too large. Please send a clip under 20 MB.',
    'recog_rate_limited': "You've identified a lot of songs this hour. Please try again a bit later.",
    'recog_unavailable': "Song recognition isn't available right now. Please try again later.",
    'btn_recog_download': '⬇️ Download',
    'mix_status_on': "🎧 Your weekly mix is on. Each week I'll send you personal picks and new releases from artists you follow.",
    'mix_status_off': '🎧 Get personal picks based on what you download: 5 songs every day, or a weekly mix with new releases from artists you follow.',
    'btn_mix_on': 'Turn on weekly mix',
    'btn_mix_off': 'Turn off mix',
    'mix_enabled': '✅ Weekly mix is on. Your first one is on its way.',
    'mix_disabled': 'Your mix is off.',
    'mix_header': '🎧 Your weekly mix',
    'mix_new_releases': '🆕 New from artists you follow:',
    'btn_mix_daily': '📅 Daily picks',
    'btn_mix_weekly': '🗓 Weekly mix',
    'mix_status_daily': "🎧 Daily picks are on. Every day I'll send you 5 songs based on what you've been downloading lately.",
    'mix_set_daily': '✅ Daily picks are on: 5 new songs every day, based on your recent downloads.',
    'mix_set_weekly': '✅ Weekly mix is on: personal picks and new releases once a week.',
    'mix_header_daily': "🎧 Today's 5 picks for you",
    'mix_feedback_like': '👍 Got it, more like this.',
    'mix_feedback_dislike': "👎 Got it, I'll skip songs like this.",
    'gift_intro': "🎁 Buy Premium for a friend. You'll get a link to send them, and it activates when they open it. They don't need to have used the bot before.",
    'btn_gift_menu': '🎁 Gift Premium to a friend',
    'btn_gift_weekly': '🎁 7-day gift — {stars}⭐',
    'btn_gift_monthly': '🎁 30-day gift — {stars}⭐',
    'gift_bought': '🎁 Your {days}-day gift is ready. Send this link to your friend. It works once:\n{link}',
    'btn_gift_share': '📤 Send to a friend',
    'gift_share_text': 'A Premium gift for you on HiiT Radio 🎁',
    'gift_invalid': "This gift link isn't valid or was refunded.",
    'gift_already_used': 'This gift has already been redeemed.',
    'gift_redeemed_buyer': '🎁 Your gift was just redeemed.',
    'gift_revoked_recipient': 'A Premium gift you redeemed was refunded by the buyer, so it has been removed.',
    'payment_delayed': 'Your payment went through, but delivery is delayed. It will be applied automatically within an hour. If not, use /paysupport.',
    'payment_refunded_user': '↩️ Your payment was refunded and the purchase has been removed.',
    'premium_policy_note': 'A day pass ends at midnight Tehran time. Terms: /terms · Payment help: /paysupport',
    'terms_text': "Terms of purchase\n\n• Purchases are digital and paid with Telegram Stars.\n• A day pass adds downloads for the current day only. Unused downloads end at midnight Tehran time.\n• Premium lasts for the number of days shown. A gift link works once and activates when it's opened.\n• Refunds: send your request through /paysupport. Each request is reviewed by the admin. A refund removes the purchase, including a gift that was already redeemed.\n• Voice notes and videos you send for song recognition are passed to a third-party recognition service and aren't stored by this bot.\n• The service depends on third parties and may change or be interrupted.",
    'paysupport_intro': 'Tell me what went wrong with your payment in your next message.\n\nYour recent payments:\n{payments}',
    'paysupport_none': 'None on record.',
    'prompt_paysupport': 'Tell me what went wrong with your payment.',
    'paysupport_sent': "✅ Sent to the admin. You'll get a reply here.",
    'vip_evt_payments_reconciled': 'Stars payments reconciled',
    'vip_fld_applied': 'Payments applied',
    'vip_fld_refunded': 'Refunds applied',
    "creds_header": "Credentials status:",
    "creds_yt_section": "▶ YouTube (audio downloads — all links)",
    "creds_yt_anon": "  ✓ Downloads run without cookies",
    "creds_yt_fallback_file": "  • Fallback if YouTube refuses: {path}",
    "creds_yt_fallback_browser": "  • Fallback if YouTube refuses: browser {browser}",
    "creds_yt_blocked_hint": "    → YouTube may be blocking this IP — see SETUP_CREDENTIALS.md",
    "creds_result_fail": "Result: YouTube is not ready — see the probe detail above.",
    "creds_yt_live_ok": "  ✓ Live probe: {detail}",
    "creds_yt_live_fail": "  ✗ Live probe: {detail}",
    "creds_spotify_section": "▶ Spotify API (metadata only — audio from YouTube)",
    "creds_spotify_ok": "  ✓ SPOTIFY_CLIENT_ID / SECRET set in .env",
    "creds_spotify_embed_note": "  (On 403 errors, embed is used for track/album/playlist links)",
    "creds_spotify_missing": "  ✗ Missing CLIENT_ID/SECRET — Spotify links use embed",
    "creds_result_ok": "Result: YouTube is ready for downloads.",
    "admin_stats_users": "Users: {count}",
    "admin_stats_downloads": "Downloads: {count}",
    "admin_stats_cache_rate": "Cache hit rate: {pct} ({cached}/{total})",
    "admin_stats_top_artists": "Top artists:",
    "admin_stats_top_songs": "Top tracks:",
    "admin_stats_platforms": "Platforms:",
    "admin_stats_skipped_changelog": "Skipped changelogs (DB): {count}",
    "admin_stats_error_reports": "Submitted user reports: {count}",
    "admin_stats_footer": "Full dashboard: /report  ·  User reports: /reports",
    "admin_channelid_in_channel": "Chat id: `{chat_id}`\n\nIn .env:\nVIP_LOG_CHANNEL_ID={chat_id}",
    "admin_channelid_chat_id": "Chat id: `{chat_id}`",
    "admin_channelid_type": "Type: {chat_type}",
    "admin_channelid_title": "Title: {title}",
    "admin_channelid_username": "Username: @{username}",
    "admin_channelid_env_hint": "\nAdd to .env:\nVIP_LOG_CHANNEL_ID={chat_id}",
    "admin_vip_startup_broken": (
        "⚠️ VIP logging is not working.\n"
        "Make the bot a private channel admin, set VIP_LOG_CHANNEL_ID in .env, "
        "then run /viplogtest."
    ),
    "admin_vip_env_missing": "VIP_LOG_CHANNEL_ID is not set in .env",
    "admin_vip_not_admin": "Bot is not a channel administrator",
    "admin_vip_no_post": "Bot cannot post messages in the channel",
    "admin_vip_not_member": "Bot is not a chat member (status: {status})",
    "admin_vip_test_title": "VIP log test",
    "admin_vip_test_channel": "Channel: {title}",
    "admin_vip_test_id": "Id: {chat_id}",
    "admin_vip_send_failed": "Could not send message — check server logs",
    "admin_vip_test_ok": "Test message sent to {title} (id={chat_id})",
    "admin_vip_forbidden_hint": (
        "{error}. Make the bot a channel admin with post permission. "
        "Chat id must be numeric (e.g. -1001234567890)."
    ),
    "admin_vip_status_disabled": (
        "VIP logging is disabled.\n\n"
        "1. Add the bot as admin of a private channel (with post permission)\n"
        "2. In the channel run /channelid@HiiTRadioBot or forward a post\n"
        "3. In .env set:\nVIP_LOG_CHANNEL_ID=-100xxxxxxxxxx\n"
        "4. Restart the bot\n\n"
        "Test: /viplogtest"
    ),
    "admin_vip_status_enabled": (
        "VIP_LOG_CHANNEL_ID={channel}\n"
        "Parsed id: {parsed}\n\n"
        "Send a test: /viplogtest"
    ),
    "vip_log_user_fmt": "id={user_id}",
    "vip_evt_startup": "Bot startup",
    "vip_evt_shutdown": "Bot shutdown",
    "vip_evt_gate_denied": "Blocked — not a channel member",
    "vip_evt_rate_limit": "Rate limit",
    "vip_evt_dl_start": "Download started",
    "vip_evt_cache_hit": "Cache hit",
    "vip_evt_request": "Request",
    "vip_evt_dl_ok": "Download OK",
    "vip_evt_dl_fail": "Download failed",
    "vip_evt_error": "Error",
    "vip_evt_user_report": "User error report",
    "vip_evt_pl_start": "Playlist started",
    "vip_evt_pl_track": "Playlist — track",
    "vip_evt_pl_done": "Playlist finished",
    "vip_evt_broadcast": "Broadcast",
    "vip_evt_cookie_health": "YouTube cookie health",
    "vip_evt_button": "Button",
    "vip_evt_inline": "Inline",
    "vip_evt_command": "Command",
    "vip_evt_message": "Message",
    "vip_evt_channel_post": "Channel post",
    "vip_evt_update": "Update",
    "vip_fld_user": "User",
    "vip_fld_chat": "Chat",
    "vip_fld_data": "Data",
    "vip_fld_search": "Query",
    "vip_fld_text": "Text",
    "vip_fld_kind": "Kind",
    "vip_fld_gate": "Gate",
    "vip_fld_vip_log": "VIP log",
    "vip_fld_youtube": "YouTube",
    "vip_fld_wait": "Wait",
    "vip_fld_song": "Track",
    "vip_fld_artist": "Artist",
    "vip_fld_source": "Source",
    "vip_fld_platform": "Platform",
    "vip_fld_cached": "Cached",
    "vip_fld_playlist": "Playlist",
    "vip_fld_reason": "Reason",
    "vip_fld_message": "Message",
    "vip_fld_detail": "Detail",
    "vip_fld_error_kind": "Kind",
    "vip_fld_error_code": "Code",
    "vip_fld_collection": "Collection",
    "vip_fld_count": "Count",
    "vip_fld_progress": "Progress",
    "vip_fld_status": "Status",
    "vip_fld_sent": "Sent",
    "vip_fld_failed": "Failed",
    "vip_fld_stop_reason": "Stop reason",
    "vip_fld_health": "Status",
    "vip_fld_channel": "Channel",
    "vip_val_yes": "yes",
    "vip_val_no": "no",
    "vip_val_healthy": "OK",
    "vip_val_unhealthy": "FAIL",
    "vip_cookie_alert_detail": (
        "YouTube cookies look invalid or expired. Re-export cookies.txt with a logged-in "
        "session (non-empty SID / __Secure-*PSID)."
    ),
    "vip_fld_removed": "Removed",
    "vip_evt_job_cancel": "User job cancelled",
    "vip_evt_cache_sweep": "Cache sweep",
    "vip_evt_cache_sweep_fallback": "Cache sweep (fallback)",
    "vip_evt_cache_sweep_startup": "Cache sweep (startup)",
    "vip_evt_progress": "Progress",
    "vip_fld_label": "Label",
}
