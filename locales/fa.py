"""Persian (fa) locale strings for the HiiT Radio bot."""

STRINGS = {
    # --- generic ---
    "unknown": "نامشخص",

    # --- platforms ---
    "platform_spotify": "اسپاتیفای",
    "platform_apple": "اپل موزیک",
    "platform_youtube": "یوتیوب",
    "platform_soundcloud": "ساندکلاود",
    "platform_deezer": "دیزر",
    "platform_shazam": "شازم",
    "platform_cache": "کش",
    "platform_community": "جامعه",

    # --- download buttons ---
    "btn_redownload": "🔄 دانلود مجدد: {label}",
    "btn_download_indexed": "{index}. دانلود «{label}»",
    "btn_download": "دانلود «{label}»",

    # --- start / help / about ---
    "start_friend_name": "دوست عزیز",
    "start_text": (
        "سلام {name}! 🎶\n\n"
        "به HiiT Radio خوش اومدی — ربات دانلود موزیک بدون محدودیت!\n\n"
        "فقط کافیه لینک آهنگ، آلبوم یا پلی‌لیست رو بفرستی "
        "(اسپاتیفای · اپل موزیک · دیزر · شازم · یوتیوب · ساندکلاود) "
        "یا اسم آهنگ رو بنویسی — بقیه‌اش با من.\n\n"
        "از دکمه‌های زیر شروع کن 👇"
    ),
    # --- slash command menu (Telegram Menu button) ---
    "cmd_start": "باز کردن منوی اصلی",
    "cmd_search": "جستجوی آهنگ",
    "cmd_artist": "مرور هنرمند",
    "cmd_follow": "دنبال کردن هنرمند",
    "cmd_following": "هنرمندان دنبال‌شده",
    "cmd_history": "تاریخچه دانلود",
    "cmd_liked": "علاقه‌مندی‌ها",
    "cmd_top": "محبوب‌ترین‌ها",
    "cmd_discover": "پیشنهاد شخصی",
    "cmd_quality": "کیفیت صدا",
    "cmd_premium": "وضعیت پریمیوم",
    "cmd_invite": "دعوت دوست",
    "cmd_submit": "ارسال آهنگ خودت",
    "cmd_uploads": "آهنگ‌های ارسالی تو",
    "cmd_support": "پشتیبانی",
    "cmd_lang": "تغییر زبان",
    "cmd_help": "راهنمای ربات",
    "cmd_aboutme": "درباره HiiT Radio",
    "cmd_stop": "لغو دانلود جاری",
    "cmd_admin": "پنل مدیریت",
    "cmd_stats": "آمار ربات",
    "cmd_report": "داشبورد",
    "cmd_reports": "گزارش‌های کاربران",
    "cmd_users": "لیست کاربران",
    "cmd_user": "جزئیات کاربر",
    "cmd_export": "خروجی پایگاه داده",
    "cmd_cookies": "وضعیت کوکی یوتیوب",
    "cmd_creds": "وضعیت اعتبارنامه‌ها",
    "cmd_broadcast": "پیام همگانی",
    "cmd_grant": "گرنت پریمیوم",
    "cmd_topup": "شارژ سهمیه دانلود",
    "cmd_supportend": "پایان گفتگوی پشتیبانی",

    "help_text": (
        "چطور استفاده کنم؟\n\n"
        "۱. لینک آهنگ، آلبوم یا پلی‌لیست بفرست\n"
        "   (اسپاتیفای · اپل موزیک · دیزر · شازم · یوتیوب · ساندکلاود)\n"
        "۲. یا اسم آهنگ و هنرمند رو بنویس\n"
        "۳. از دکمه‌های زیر برای جستجو، هنرمند، کیفیت و بقیه استفاده کن\n"
        "۴. یا اینلاین: {bot_inline} نام آهنگ — توی هر چتی\n\n"
        "سقف روزانه رایگان: ۱۰ دانلود (پریمیوم: {premium_daily_limit}).\n"
        "هر وقت خواستی با /stop دانلود جاری را متوقف کن."
    ),
    "aboutme_text": (
        "🎙 درباره HiiT Radio\n"
        "\n"
        "این ربات رو من، {developer_name}، ساختم تا راحت‌تر موزیک دانلود کنی.\n"
        "\n"
        "📻 کانال: {channel}{developer_line}\n"
        "\n"
        "چی کار می‌کنه؟\n"
        "• لینک اسپاتیفای / اپل / دیزر / شازم / یوتیوب / ساندکلاود\n"
        "• جستجو و مرور هنرمند از دکمه‌های منو\n"
        "• تنظیم کیفیت صدا از منو\n"
        "• پیشنهاد شخصی از دکمه پیشنهاد\n"
        "\n"
        "اگه ایده یا باگی داشتی، پیام بده — خوشحال می‌شم بشنوم 😊"
    ),
    "aboutme_developer_line": "\n💬 توسعه‌دهنده: {username}",

    # --- history ---
    "history_empty": "هنوز چیزی دانلود نکردی — یه آهنگ بفرست تا اینجا ثبت بشه 🎧",
    "history_header": "📜 دانلودهای اخیرت:\n",

    # --- discover ---
    "discover_empty_history": (
        "برای پیشنهاد شخصی، اول چند تا آهنگ دانلود کن — بعد /discover رو بزن 🎧"
    ),
    "discover_not_configured": (
        "پیشنهاد هوشمند فعلاً فعال نیست.\nبه زودی دوباره امتحان کن."
    ),
    "discover_preparing": "⏳ دارم برات آهنگ پیشنهاد می‌دم...",
    "discover_llm_phase": "در حال فکر کردن روی سلیقه‌ات...",
    "discover_resolve_phase": "در حال پیدا کردن آهنگ‌ها ({done}/{total})...",
    "discover_llm_error": "الان نتونستم پیشنهاد بدم — یه کم دیگه دوباره امتحان کن 🙏",
    "discover_no_results": "فعلاً پیشنهاد تازه‌ای ندارم — بعداً دوباره امتحان کن.",
    "discover_header": "🎧 پیشنهاد برای تو:\n",

    # --- cancel / jobs ---
    "cancel_ok": "⏹ درخواست توقف ثبت شد — کار جاری به زودی متوقف می‌شه.",
    "cancel_ok_many": "⏹ درخواست توقف برای {count} کار ثبت شد — به زودی متوقف می‌شن.",
    "cancel_no_job": "الان کار فعالی از طرف تو در حال اجرا نیست.",
    "too_many_jobs": (
        "همزمان بیشتر از {limit} کار نمی‌تونی اجرا کنی.\n"
        "صبر کن تموم بشه یا با /stop متوقفش کن."
    ),
    "download_cancelled": "متوقف شد.",
    "work_cancelled": "کار لغو شد.",

    # --- preview ---
    "preview_caption": "🎧 پیش‌نمایش ۳۰ ثانیه‌ای",
    "preview_caption_title": "🎧 پیش‌نمایش ۳۰ ثانیه‌ای\n{title}",
    "preview_caption_full": "🎧 پیش‌نمایش ۳۰ ثانیه‌ای\n{title} — {artist}",

    # --- quota / tiers ---
    "rate_limit": "فعلاً به سقف دانلود رسیدی — {minutes} دقیقه دیگه برگرد 🙏",
    "tier_free": "رایگان",
    "tier_premium": "پریمیوم",
    "tier_unlimited": "نامحدود",
    "quota_exceeded": (
        "به سقف دانلود امروز رسیدی ({used}/{limit}) — طرح: {tier}.\n"
        "می‌تونی با ستاره تلگرام سقف امروز رو بالا ببری، "
        "پریمیوم بگیری، یا ۳ دوست دعوت کنی."
    ),

    # --- premium status ---
    "premium_status_title": "⭐ وضعیت اشتراک",
    "premium_plan": "طرح: {tier}",
    "premium_expires": "انقضا: {expires}",
    "premium_limit_unlimited": "سقف امروز: نامحدود",
    "premium_limit_today": "دانلود امروز: {used}/{limit}",
    "premium_day": "تاریخ: {day}",
    "premium_footer": (
        "روزپس: +{topup} دانلود | پریمیوم هفتگی/ماهانه: {premium_daily} در روز"
    ),

    # --- invite / referral ---
    "invite_status": (
        "🎁 دعوت دوست\n"
        "پیشرفت: {toward}/{needed} (مجموع تأییدشده: {credited})\n"
        "در انتظار عضویت کانال: {pending}\n\n"
        "با هر ۳ دوست جدید که از لینک تو وارد بشن و عضو کانال بشن، "
        "+{topup} دانلود امروز بهت اضافه می‌شه.\n\n"
        "لینک دعوت:\n{link}"
    ),
    "referral_topup_granted": (
        "🎉 سه دعوتت تکمیل شد — +{amount} دانلود امروز به حسابت اضافه شد.\n"
        "با /invite پیشرفت بعدیت رو ببین."
    ),

    # --- payments ---
    "payment_failed": "پرداخت ثبت نشد — دوباره از /premium تلاش کن.",
    "payment_already_processed": "این پرداخت قبلاً اعمال شده.",
    "payment_bonus_ok": "✅ +{amount} دانلود برای امروز ({day}) فعال شد.",
    "payment_premium_ok": "✅ اشتراک {tier} فعال شد تا {expires}.",
    "btn_buy_daypass": "🔓 +{amount} دانلود امروز — {stars}⭐",
    "btn_buy_weekly": "⭐ پریمیوم ۷ روزه — {stars}⭐",
    "btn_buy_monthly": "⭐ پریمیوم ۳۰ روزه — {stars}⭐",
    "btn_invite": "🎁 دعوت دوست",

    # --- admin grants ---
    "grant_ok": "✅ کاربر {user_id}: {tier} تا {expires}",
    "topup_ok": "✅ کاربر {user_id}: +{amount} برای {day}",
    "grant_user_notice": (
        "🎁 اشتراک {tier} به مدت {days} روز تا {expires} به حسابت اضافه شد.\n"
        "هر وقت خواستی آهنگ بفرست."
    ),
    "topup_user_notice": (
        "🎁 +{amount} دانلود اضافه برای امروز ({day}) به حسابت اضافه شد."
    ),
    "grant_notify_failed": (
        "⚠️ پیام به کاربر نرسید — شاید هنوز ربات را استارت نکرده."
    ),

    # --- download flow ---
    "searching": "⏳ دارم آهنگت رو پیدا می‌کنم...",
    "downloading": "⏳ دارم دانلود می‌کنم...",
    "metadata_not_found": "نتیجه‌ای پیدا نشد — لینک یا نام آهنگ رو دوباره بفرست 🙏",
    "not_music_query": "این شبیه نام آهنگ نیست — لینک موزیک یا «هنرمند - آهنگ» بفرست",
    "collection_not_found": (
        "نتونستم این آلبوم یا پلی‌لیست رو بشناسم — لینک رو چک کن و دوباره بفرست."
    ),
    "send_failed": "ارسال آهنگ ممکن نشد — لطفاً دوباره تلاش کن 🙏",
    "download_not_found": "نسخه کامل پیدا نشد — شاید با اسم دیگه‌ای جستجو کنی بهتر بشه.",
    "download_not_available": (
        "این آهنگ هنوز در منابع ما نیست. اگر لینک یوتیوب یا ساندکلود داری، مستقیم بفرست."
    ),
    "download_fail_network": "مشکل اتصال — لطفاً یک دقیقه دیگر دوباره امتحان کن.",
    "download_fail_bot_check": (
        "الان دانلود ممکن نشد — یه کم دیگه دوباره امتحان کن یا اسم دیگه‌ای بفرست."
    ),
    "download_fail_timeout": "دانلود طول کشید و قطع شد — لطفاً دوباره تلاش کن 🙏",
    "download_fail_invalid": "فایل درست دانلود نشد — یه لینک یا اسم دیگه امتحان کن.",
    "record_not_found": "این مورد توی تاریخچه پیدا نشد.",
    "songs_not_found": "آهنگی پیدا نشد — یه اسم دیگه امتحان کن.",

    # --- similar ---
    "similar_preparing": "⏳ دارم آهنگ‌های مشابه پیدا می‌کنم...",
    "similar_llm_phase": "در حال پیدا کردن آهنگ‌های مشابه...",
    "similar_resolve_phase": "در حال آماده‌سازی لیست ({done}/{total})...",
    "similar_header": "🎧 مشابه «{title}»:\n",
    "similar_header_with_artist": "🎧 مشابه «{title} — {artist}»:\n",
    "similar_not_found": "آهنگ مشابهی پیدا نشد — بعداً دوباره امتحان کن.",
    "nearby_header": "🎧 نزدیک به «{title}» — یکی را انتخاب کن:\n",
    "nearby_header_with_artist": "🎧 نزدیک به «{title} — {artist}» — یکی را انتخاب کن:\n",

    # --- favorites ---
    "liked_empty": "هنوز چیزی به علاقه‌مندی‌ها اضافه نکردی ❤️",
    "liked_header": "❤️ علاقه‌مندی‌هات:\n",
    "favorite_added": "به علاقه‌مندی‌ها اضافه شد: {title}",
    "favorite_removed": "از علاقه‌مندی‌ها حذف شد: {title}",
    "favorite_missing": "این آهنگ برای علاقه‌مندی پیدا نشد.",

    # --- top ---
    "top_header": "🏆 محبوب‌ترین‌ها ({period}):\n",
    "top_empty": "فعلاً آماری برای این بازه نیست.",
    "top_artists_header": "🎤 خوانندگان برتر ({period}):\n",
    "chart_stats": "· بهترین رتبه #{peak} · {weeks} هفته",
    "chart_legend": "▲▼ تغییر نسبت به دورهٔ قبل · 🆕 تازه‌وارد",
    "chart_tab_songs": "🎵 آهنگ‌ها",
    "chart_tab_artists": "🎤 خوانندگان",
    "top_period_day": "۲۴ ساعت",
    "top_period_week": "هفته",
    "top_period_all": "همه زمان‌ها",
    "cmd_new": "تازه‌ها",
    "menu_new_releases": "🆕 تازه‌ها",
    "new_releases_header": "🆕 انتشارهای تازه ({days} روز اخیر) از هنرمندانی که دنبال می‌شوند و هنرمندان برتر این هفته:",
    "new_releases_loading": "⏳ در حال جمع‌آوری انتشارهای تازه… یک دقیقهٔ دیگر دوباره /new را بزنید.",
    "new_releases_empty": "در {days} روز اخیر انتشار تازه‌ای از هنرمندان دنبال‌شده یا برتر نبوده است. با /follow هنرمندان را دنبال کنید تا انتشارهایشان اینجا بیاید.",

    # --- lyrics / artwork ---
    "lyrics_not_found": "متن این آهنگ پیدا نشد.",
    "lyrics_header": "📝 {title}\n\n",
    "lyrics_header_with_artist": "📝 {title} — {artist}\n\n",
    "artwork_not_found": "کاور این آهنگ پیدا نشد.",
    "artwork_sending": "در حال آماده‌سازی کاور...",

    # --- picks / inline ---
    "pick_expired": "این انتخاب منقضی شده — دوباره جستجو کن.",
    "pick_expired_short": "این انتخاب منقضی شده — دوباره امتحان کن.",
    "more_by_artist": "🎵 آهنگ‌های بیشتر از {artist}:\n",
    "inline_description": "{artist} — برای دانلود لمس کن",

    # --- channel gate ---
    "gate_denied": (
        "برای استفاده از ربات، اول عضو کانال @{channel} شو 🙏\n\n"
        "https://t.me/{channel}\n\n"
        "بعد از عضویت، دوباره امتحان کن."
    ),
    "gate_alert": "ابتدا عضو کانال شو.",

    # --- playlists ---
    "playlist_empty": "هیچ آهنگی توی این مجموعه پیدا نشد.",
    "playlist_default_name": "پلی‌لیست",
    "playlist_start": (
        "📋 شروع دانلود: {name}\n"
        "تعداد: {total} آهنگ\n\n"
        "/stop برای توقف کار جاری"
    ),
    "playlist_capped": (
        "این پلی‌لیست {original} آهنگ داره. فقط {limit} تای اول رو می‌فرستم."
    ),
    "playlist_cancelled": "متوقف شد. ارسال شده: {sent}/{total}",
    "playlist_rate_limited": "محدودیت نرخ ({minutes} دقیقه). ارسال شده: {sent}/{total}",
    "playlist_summary": "ارسال شده: {sent}/{total}",
    "playlist_summary_failed": "ارسال شده: {sent}/{total} | ناموفق: {failed}",
    "playlist_zip_sending": "📦 در حال ساخت ZIP ({count} آهنگ) — {name}...",
    "playlist_zip_caption": "📦 {name} — {count} آهنگ",

    # --- progress ---
    "progress_update": "📥 {label} {bar} {pct}%{counter}{detail_line}{eta_line}",
    "progress_counter": " — آهنگ {current} از {total}",
    "progress_eta": "\n⏳ حدودا {m}:{s:02d}",
    "progress_done": "✅ {label} تمام شد.",
    "progress_done_with_summary": "✅ {label} تمام شد.\n{summary}",
    "progress_fail": "❌ {label} ناموفق بود.",
    "progress_fail_with_reason": "❌ {label} ناموفق بود.\n{reason}",
    "progress_label_track": "آهنگ",
    "progress_label_download": "در حال دانلود",
    "progress_label_playlist": "پلی‌لیست",
    "progress_label_similar": "مشابه",
    "progress_label_lyrics": "متن آهنگ",
    "progress_label_discover": "پیشنهاد",
    "progress_searching": "در حال جستجو...",
    "progress_searching_n": "در حال جستجو ({current}/{total})...",
    "progress_downloading": "در حال دانلود...",
    "progress_downloading_audio": "در حال دانلود فایل صوتی...",
    "progress_preparing_link": "آماده‌سازی لینک دانلود...",
    "progress_starting_download": "شروع دانلود...",
    "progress_tagging": "برچسب‌گذاری و کاور...",
    "progress_sending": "در حال ارسال به تلگرام...",
    "progress_ready": "آماده شد",
    "progress_cache_fast": "ارسال سریع از کش...",
    "progress_ready_send": "آماده ارسال به تلگرام...",
    "progress_search_download": "در حال جستجو و دانلود...",
    "progress_preparing": "در حال آماده‌سازی...",
    "progress_fetching_lyrics": "در حال دریافت متن آهنگ...",

    # --- error reporting ---
    "error_report_button": "📩 گزارش به پشتیبان",
    "error_retry_button": "🔄 تلاش مجدد",
    "error_retrying": "🔄 در حال تلاش مجدد...",
    "error_retry_unavailable": (
        "تلاش مجدد برای این خطا ممکن نیست — دوباره لینک یا اسم آهنگ رو بفرست."
    ),
    "error_report_sent": "\n\n✅ گزارشت ثبت شد. ممنون!",
    "error_report_already_sent": "این خطا قبلاً گزارش شده.",
    "error_report_rate_limited": "محدودیت گزارش — فردا دوباره امتحان کن.",

    # --- support chat ---
    "support_admin_prompt": (
        "حالت پاسخ فعال — گزارش #{report_id} (کاربر {user_id})\n"
        "هر پیامی بفرستی مستقیم به کاربر می‌رسد.\n"
        "پایان گفتگو: /supportend"
    ),
    "support_user_message": (
        "📩 پیام از پشتیبان HiiT Radio\n\n"
        "{admin_text}\n\n"
        "برای پاسخ: /support متن پیام"
    ),
    "support_user_opened": (
        "پشتیبان درباره گزارش خطایت باهات تماس گرفت.\n"
        "برای پاسخ از /support استفاده کن — بقیه پیام‌ها مثل همیشه برای دانلود آهنگه."
    ),
    "support_user_closed": (
        "گفتگو با پشتیبان پایان یافت. اگر باز هم مشکلی داری، دوباره گزارش بده."
    ),
    "support_no_thread": (
        "گفتگوی فعالی با پشتیبان نداری.\n"
        "اول از دکمه «📩 گزارش به پشتیبان» روی پیام خطا استفاده کن؛ "
        "بعد از پاسخ پشتیبان می‌توانی با /support پیام بفرستی."
    ),
    "support_usage": (
        "نحوه استفاده: /support متن پیام\n"
        "فقط وقتی کار می‌کند که پشتیبان از گزارش خطایت جواب داده باشد."
    ),
    "support_admin_usage": (
        "شما ادمین هستید.\n"
        "• روی گزارش خطا «پاسخ» بزن، بعد هر پیام متنی = ارسال به کاربر\n"
        "• پایان: /supportend"
    ),
    "support_empty_message": "پیام خالی — بعد از /support متن بنویس.",
    "support_sent_admin": "✅ پیام به کاربر {user_id} ارسال شد.",
    "support_sent_user": "✅ پیامت به پشتیبان رسید.",
    "support_forward_to_admin": (
        "💬 پاسخ کاربر ({user_label}) — گزارش #{report_id}\n\n{text}"
    ),
    "support_send_failed_blocked": "ارسال ناموفق — کاربر ربات را block کرده.",
    "support_send_failed": "ارسال ناموفق — بعداً دوباره امتحان کن.",
    "support_thread_ended_admin": "گفتگو #{thread_id} بسته شد.",
    "support_thread_ended_no_open": "گفتگوی باز فعالی نیست.",
    "support_reply_button": "💬 پاسخ به کاربر",
    "support_end_button": "⏹ پایان گفتگو",
    "support_report_not_found": "گزارش پیدا نشد یا هنوز ارسال نشده.",

    # --- cookies (admin) ---
    "cookies_status_title": "🍪 وضعیت کوکی یوتیوب",
    "cookies_state_ok": "سالم",
    "cookies_state_bad": "ناسالم",
    "cookies_status_state": "وضعیت: {state}",
    "cookies_status_detail": "جزئیات: {detail}",
    "cookies_status_path": "مسیر: {path}",
    "cookies_status_updated": "آخرین به‌روزرسانی: {updated}",
    "cookies_status_footer": (
        "برای به‌روزرسانی، فایل cookies.txt رو (خروجی Netscape از مرورگری که "
        "توی youtube.com لاگین هستی) همین‌جا به‌صورت فایل بفرست."
    ),
    "cookies_accepted": "✅ cookies.txt به‌روزرسانی شد.\nجزئیات: {detail}",
    "cookies_accepted_backup": "\nنسخه قبلی در cookies.txt.bak ذخیره شد.",
    "cookies_rejected": (
        "❌ این فایل کوکی معتبر نیست و ذخیره نشد.\n"
        "جزئیات: {detail}\n\n"
        "دوباره در حالی که توی youtube.com لاگین هستی خروجی Netscape بگیر."
    ),
    "cookies_too_large": "❌ فایل خیلی بزرگه (بیشتر از {limit_kb} کیلوبایت).",

    # --- track action buttons ---
    "btn_more_by_artist": "آهنگ‌های بیشتر",
    "btn_similar": "آهنگ‌های مشابه",
    "btn_lyrics": "متن آهنگ",
    "btn_artwork": "🖼 کاور آهنگ",
    "btn_report_track": "⚠️ گزارش مشکل",
    "track_report_sent": "✅ ممنون — گزارشت به پشتیبان ارسال شد.",
    "track_report_user_message": "کاربر این آهنگ را گزارش کرد (اشتباه / عدم تطابق با لینک / مشکل دیگر).",
    "btn_favorite_add": "❤️ علاقه‌مندی",
    "btn_favorite_remove": "💔 حذف علاقه‌مندی",

    # --- search ---
    "prompt_search": "🔍 اسم آهنگ یا هنرمند رو بفرست:",
    "prompt_artist": "🎙 اسم هنرمند رو بفرست:",
    "prompt_follow": "🔔 اسم هنرمندی که می‌خوای دنبال کنی رو بفرست:",
    "prompt_support": "💬 پیام خودت برای پشتیبان رو بنویس:",
    "prompt_cancelled": "⏹ ورود متن لغو شد.",
    "search_usage": "نحوه استفاده:\n/search نام آهنگ یا هنرمند",
    "search_empty": "نتیجه‌ای پیدا نشد — عبارت دیگه‌ای امتحان کن.",
    "search_header": "🔍 نتایج جستجو برای «{query}»:",
    "search_hit_line": "{index}. [{kind}] {name}{sub}",
    "search_kind_track": "آهنگ",
    "search_kind_album": "آلبوم",
    "search_kind_playlist": "پلی‌لیست",
    "search_kind_artist": "هنرمند",

    # --- artist ---
    "artist_usage": "نحوه استفاده:\n/artist نام هنرمند",
    "artist_not_found": "هنرمند «{name}» پیدا نشد.",
    "artist_header": "🎤 {name}",
    "artist_top_header": "برترین آهنگ‌ها:",
    "artist_albums_header": "آلبوم‌ها:",

    # --- quality ---
    "quality_hint_128": "کم‌حجم — مناسب فضای کم",
    "quality_hint_192": "متعادل — کیفیت خوب",
    "quality_hint_256": "پیش‌فرض ربات",
    "quality_hint_320": "بهترین MP3",
    "quality_hint_original": "بدون تبدیل — همان فایل منبع",
    "quality_status_kbps": "🎚 کیفیت فعلی: {value} kbps",
    "quality_status_original": "🎚 کیفیت فعلی: original (بدون تبدیل)",
    "quality_status_footer": "یکی از دکمه‌ها رو بزن.",
    "quality_set_kbps": "✅ کیفیت روی {value} kbps تنظیم شد.",
    "quality_set_original": "✅ کیفیت روی original (بدون تبدیل) تنظیم شد.",
    "quality_invalid": "کیفیت نامعتبر. گزینه‌ها: 128 · 192 · 256 · 320 · original",

    # --- artist follow ---
    "follow_success": "✅ هنرمند «{artist}» دنبال شد — وقتی آلبوم جدید بذاره بهت خبر می‌دم!",
    "unfollow_success": "🔕 دنبال‌کردن «{artist}» لغو شد.",
    "already_following": "قبلاً «{artist}» رو دنبال کردی.",
    "not_following": "هنوز هیچ هنرمندی رو دنبال نکردی — از دکمه دنبال‌کردن هنرمند شروع کن!",
    "following_header": "🎙 هنرمندان دنبال‌شده:",
    "following_alerts_legend": "🔔 اعلان انتشار تازه روشن · 🔕 بی‌صدا (همچنان دنبالشان می‌کنید)",
    "artist_alerts_muted": "🔕 اعلان‌های انتشار تازهٔ {name} بی‌صدا شد. همچنان دنبالش می‌کنید؛ از /following دوباره روشن کنید.",
    "artist_alerts_unmuted": "🔔 اعلان‌های انتشار تازهٔ {name} دوباره روشن شد.",
    "btn_mute_artist_alerts": "🔕 بی‌صدا کردن این هنرمند",
    "follow_usage": "نحوه استفاده:\n/follow نام هنرمند",
    "btn_follow": "🔔 دنبال‌کردن {artist}",
    "btn_unfollow": "🔕 لغو دنبال‌کردن {artist}",
    "new_release_notification": (
        "🔔 انتشار جدید!\n"
        "\n"
        "🎤 {artist}\n"
        "💿 {album}{date_line}\n"
        "\n"
        "برای دانلود آلبوم دکمه زیر رو بزن 👇"
    ),
    "new_release_date_line": "\n📅 {date}",

    # --- main menu ---
    "menu_follow": "🔔 دنبال‌کردن هنرمند",
    "menu_support": "💬 پشتیبانی",
    "menu_search": "🔎 جستجوی آهنگ",
    "menu_artist": "🎙 مرور هنرمند",
    "menu_quality": "🎛 کیفیت صدا",
    "cmd_browse": "مرور بر اساس سبک",
    "menu_browse": "🎼 سبک‌ها",
    "browse_header": "🎼 یک سبک را انتخاب کنید تا آهنگ‌های برتر فعلی‌اش را ببینید (چارت‌های Deezer):",
    "browse_btn_genres": "⬅️ سبک‌ها",
    "browse_empty": "الان چارت {genre} در دسترس نیست. بعداً دوباره امتحان کنید.",
    "browse_genre_header": "🎼 {genre} — آهنگ‌های برتر",
    "browse_btn_all": "⬇️ دانلود هر {count} آهنگ",
    "menu_help": "📚 راهنمای کامل",
    "menu_history": "🕐 تاریخچه دانلود",
    "menu_liked": "💖 علاقه‌مندی‌ها",
    "cmd_playlists": "پلی‌لیست‌های شما",
    "menu_playlists": "🎶 پلی‌لیست‌ها",
    "btn_add_playlist": "➕ پلی‌لیست",
    "upl_empty": "هنوز پلی‌لیستی ندارید. یکی بسازید، سپس با دکمهٔ ➕ پلی‌لیست زیر هر آهنگ، آهنگ اضافه کنید.",
    "upl_header": "🎶 پلی‌لیست‌های شما ({count}/{max})",
    "upl_btn_new": "➕ پلی‌لیست جدید",
    "upl_view_header": "🎶 {name}\n{count} آهنگ · {visibility}",
    "upl_public": "عمومی",
    "upl_private": "خصوصی",
    "upl_followers": "⭐ {count} دنبال‌کننده",
    "upl_no_tracks": "هنوز آهنگی ندارد. با دکمهٔ ➕ پلی‌لیست زیر هر آهنگ، آهنگ اضافه کنید.",
    "upl_page": "صفحهٔ {page}/{pages}",
    "upl_btn_download": "⬇️ دانلود همه",
    "upl_btn_edit": "↕️ ویرایش آهنگ‌ها",
    "upl_btn_rename": "✏️ تغییر نام",
    "upl_btn_make_private": "🔒 خصوصی کن",
    "upl_btn_make_public": "🌐 عمومی کن",
    "upl_btn_share": "🔗 اشتراک‌گذاری",
    "upl_btn_delete": "🗑 حذف",
    "upl_btn_unfollow": "لغو دنبال‌کردن",
    "upl_btn_follow": "⭐ دنبال کن",
    "upl_btn_all": "⬅️ همهٔ پلی‌لیست‌ها",
    "upl_btn_remove": "✖️ حذف",
    "upl_btn_done": "✅ تمام",
    "upl_edit_header": "↕️ ویرایش {name}: با ⬆️ ⬇️ جابه‌جا یا حذف کنید.",
    "upl_pick": "این آهنگ به کدام پلی‌لیست اضافه شود؟",
    "upl_not_found": "پلی‌لیست پیدا نشد یا خصوصی است.",
    "upl_name_empty": "نام نمی‌تواند خالی باشد. یک نام برای پلی‌لیست بفرستید.",
    "upl_limit_playlists": "به سقف {max} پلی‌لیست رسیده‌اید. یکی را حذف کنید یا برای ظرفیت بیشتر پریمیوم بگیرید.",
    "upl_track_expired": "این دکمه منقضی شده است. آهنگ را دوباره باز کنید و دوباره امتحان کنید.",
    "upl_track_exists": "از قبل در {name} هست.",
    "upl_limit_tracks": "این پلی‌لیست پر است ({max} آهنگ). پریمیوم سقف را بالا می‌برد.",
    "upl_track_added": "✅ {title} به {name} اضافه شد.",
    "upl_renamed": "✅ نام تغییر کرد.",
    "upl_created": "✅ {name} ساخته شد.",
    "upl_ask_name": "یک نام برای پلی‌لیست جدید بفرستید.",
    "upl_ask_rename": "نام جدید {name} را بفرستید.",
    "upl_share": "🔗 {name} اکنون عمومی است. هر کسی با این لینک می‌تواند آن را باز و دنبال کند:\n{link}",
    "upl_btn_delete_yes": "🗑 بله، حذف کن",
    "upl_btn_delete_no": "انصراف",
    "upl_delete_confirm": "{name} حذف شود؟ این کار برگشت‌پذیر نیست.",
    "upl_deleted": "🗑 {name} حذف شد.",
    "menu_top": "🔥 محبوب‌ترین‌ها",
    "menu_discover": "🎯 پیشنهاد شخصی",
    "menu_following": "🔔 هنرمندان من",
    "menu_invite": "🎁 دعوت دوست",
    "menu_premium": "💠 پریمیوم",
    "menu_aboutme": "🤖 درباره ربات",
    "menu_cancel": "⛔ لغو کار جاری",
    "btn_stop": "⏹ توقف",
    "btn_stop_ack": "در حال توقف…",
    "menu_back": "🔙 بازگشت به منو",
    "menu_lang": "🌐 زبان",
    "menu_admin": "🛠 مدیریت",
    "menu_admin_back": "🔙 پنل مدیریت",
    "admin_menu_text": "🛠 پنل مدیریت — یک ابزار را انتخاب کن:",
    "admin_stats": "📊 آمار",
    "admin_report": "📈 داشبورد",
    "admin_reports": "📋 گزارش کاربران",
    "admin_users": "👥 کاربران",
    "admin_creds": "🔑 اعتبارنامه‌ها",
    "admin_cookies": "🍪 کوکی",
    "admin_export": "📤 خروجی",
    "admin_viplog": "🧪 لاگ VIP",
    "admin_broadcast": "📣 پیام همگانی",
    "admin_changelog": "✨ تغییر‌لاگ",
    "admin_channelid": "🆔 شناسه کانال",
    "admin_grant": "➕ گرنت",
    "admin_topup": "💰 شارژ سهمیه",
    "admin_user_music": "🎵 موسیقی کاربران",
    "menu_submit_music": "📤 ارسال آهنگ",
    "menu_my_submissions": "📋 آپلودهای من",
    "admin_broadcast_usage": "نحوه استفاده: /broadcast <پیام>",
    "admin_grant_usage": "نحوه استفاده: /grant <user_id> <premium|unlimited> <days>",
    "admin_topup_usage": "نحوه استفاده: /topup <user_id> [amount]",
    "admin_channelid_usage": (
        "یک پیام از کانال VIP را به این چت فوروارد کن (با حفظ نام فرستنده).\n"
        "یا در خود کانال /channelid را بزن."
    ),
    "awiz_cancel": "❌ انصراف",
    "awiz_confirm": "✅ تأیید",
    "awiz_cancelled": "لغو شد.",
    "awiz_invalid_user": "این شناسه کاربر معتبر نیست. یک عدد، @username، یا یکی از کاربران زیر را بفرست.",
    "awiz_pick_user": "برای چه کسی؟\nشناسه کاربر یا @username بفرست، یا از لیست انتخاب کن.",
    "awiz_grant_tier": "گرنت برای {user} — کدام پلن؟",
    "awiz_tier_premium": "⭐ پریمیوم",
    "awiz_tier_unlimited": "♾ نامحدود",
    "awiz_grant_days": "{user} → {tier}\nچند روز؟",
    "awiz_days_7": "۷ روز",
    "awiz_days_30": "۳۰ روز",
    "awiz_days_90": "۹۰ روز",
    "awiz_days_custom": "دلخواه…",
    "awiz_grant_days_custom": "تعداد روز را بفرست (مثلاً ۱۴).",
    "awiz_grant_confirm": "گرنت {tier} برای {user} به مدت {days} روز؟",
    "awiz_topup_amount": "شارژ سهمیه {user} — چند دانلود اضافه؟",
    "awiz_amt_default": "پیش‌فرض ({amount})",
    "awiz_amt_custom": "دلخواه…",
    "awiz_topup_amount_custom": "تعداد دانلود اضافه را بفرست.",
    "awiz_topup_confirm": "برای {user} امروز +{amount} دانلود اضافه شود؟",
    "awiz_broadcast_ask": "متن پیام همگانی را در پیام بعدی بفرست.",
    "awiz_broadcast_empty": "متن خالی بود — پیام را بفرست.",
    "awiz_broadcast_confirm": "این متن برای {count} کاربر ارسال شود؟\n\n{preview}",
    "awiz_broadcast_done": "پیام همگانی تمام شد: ارسال‌شده={sent}، ناموفق={failed}",
    "awiz_viplog_ask": "وضعیت لاگ VIP:\n\n{status}\n\nیک پیام آزمایشی به کانال VIP بفرستم؟",
    "awiz_viplog_send": "🧪 ارسال تست",
    "awiz_reports_ask": "گزارش کاربران — لیست را ببین یا شناسه گزارش را بفرست.",
    "awiz_reports_list": "📋 مشاهده لیست",
    "awiz_reports_id": "🔎 ورود شناسه",
    "awiz_reports_ask_id": "شناسه گزارش را بفرست (عدد).",
    "awiz_reports_bad_id": "شناسه معتبر نیست. یک عدد بفرست یا برگرد.",
    "awiz_user_ask": "شناسه کاربر یا @username بفرست، یا از لیست انتخاب کن.",
    "awiz_channelid_ask": (
        "یک پست از کانال VIP را به اینجا فوروارد کن (با حفظ نام فرستنده).\n"
        "یا در خود کانال /channelid را بزن."
    ),
    "awiz_channelid_need_forward": "باید یک پست فورواردشده از کانال باشد. فوروارد کن یا انصراف بده.",
    "awiz_export_ask": "خروجی کامل پایگاه داده به‌صورت JSON گرفته شود؟",
    "awiz_export_go": "📤 خروجی بگیر",

    # --- changelog broadcast ---
    "changelog_header": "✨ تازه‌های HiiT Radio",
    "changelog_admin_prompt": (
        "بعد از ری‌استارت، یادداشت‌های تغییر در صف پیدا شد.\n"
        "در صورت نیاز ویرایش کن، بعد بفرست — برای هر زبان یک کارت پیش‌نمایش می‌گیری "
        "تا جداگانه بفرستی، رد کنی، ویرایش کنی یا دوباره بسازی. یا رد کن تا بدون ارسال بایگانی شود."
    ),
    "changelog_admin_preview": "پیش‌نمایش یادداشت‌ها:\n{preview}",
    "changelog_btn_send": "✅ ارسال تغییر‌لاگ",
    "changelog_btn_edit": "✏️ ویرایش یادداشت‌ها",
    "changelog_btn_skip": "⏭ رد کردن",
    "changelog_btn_regenerate": "🔄 ساخت دوباره",
    "changelog_review_started": "هر زبان را پایین بررسی کن. برای هر کدام بفرست، رد کن، ویرایش کن یا دوباره بساز.",
    "changelog_lang_card": "{lang_name} ({count} کاربر)\n\n{header}\n\n{body}",
    "changelog_lang_sent": "✅ ارسال شد: {sent} موفق، {failed} ناموفق.",
    "changelog_lang_skipped": "⏭ برای {lang_name} رد شد.",
    "changelog_lang_regenerating": "⏳ در حال ساخت دوباره {lang_name}…",
    "changelog_lang_edit_prompt": "متن تغییر‌لاگ {lang_name} را در پیام بعدی بفرست.",
    "changelog_lang_edit_saved": "✅ متن {lang_name} به‌روز شد.",
    "changelog_lang_edit_empty": "پیام خالی بود — متن تغییر‌لاگ {lang_name} را بفرست.",
    "changelog_lang_llm_failed": "ساخت متن برای {lang_name} ممکن نشد. دوباره بساز یا دستی ویرایش کن.",
    "changelog_all_done": (
        "همه زبان‌ها انجام شد. ارسال‌شده: {sent_langs}، رد‌شده: {skipped_langs}. "
        "پیام به کاربران: {sent} موفق، {failed} ناموفق."
    ),
    "changelog_edit_prompt": (
        "یادداشت‌های به‌روز تغییر‌لاگ را در پیام بعدی بفرست.\n"
        "انگلیسی هم اشکالی ندارد — LLM برای هر کاربر محلی‌سازی می‌کند.\n"
        "پیام تو جایگزین کامل یادداشت‌های در صف می‌شود."
    ),
    "changelog_edit_saved": "✅ یادداشت‌های در صف به‌روز شد. دوباره بفرست، ویرایش کن، یا رد کن.",
    "changelog_edit_empty": "پیام خالی بود — متن یادداشت‌ها را بفرست تا جایگزین شود.",
    "changelog_edit_failed": "ذخیره یادداشت‌ها ممکن نشد. دوباره تلاش کن.",
    "changelog_generating": "⏳ در حال ساخت تغییر‌لاگ چندزبانه…",
    "changelog_done": "ارسال تغییر‌لاگ تمام شد: ارسال‌شده={sent}، ناموفق={failed}",
    "changelog_skipped": "تغییر‌لاگ رد شد. یادداشت‌ها بایگانی شدند.",
    "changelog_empty": "یادداشت تغییری در صف نیست.",
    "changelog_llm_unavailable": (
        "یادداشت تغییر در صف هست، ولی LLM تنظیم نشده.\n"
        "LLM_API_KEY / LLM_API_BASE را بگذار و دوباره ری‌استارت کن — یا رد کن تا بایگانی شود."
    ),
    "changelog_llm_failed": (
        "ساخت تغییر‌لاگ با LLM ممکن نشد. یادداشت‌ها سر جایشان ماندند."
    ),
    "changelog_busy": "همین الان یک ارسال تغییر‌لاگ در حال اجراست.",
    "changelog_forbidden": "فقط ادمین می‌تواند از این استفاده کند.",
    "changelog_btn_manual_new": "✍️ تغییر‌لاگ جدید",
    "changelog_btn_skipped_list": "⏭ تغییرلاگ‌های ردشده ({count})",
    "changelog_skipped_header": "تغییرلاگ‌های ردشده ({count}) — صفحه {page}/{pages}",
    "changelog_skipped_empty": "تغییرلاگ ردشده‌ای وجود ندارد.",
    "changelog_skipped_line": "#{id} · {date} · {langs} · {preview}",
    "changelog_skipped_detail": "تغییرلاگ ردشده #{id}\nتاریخ: {date}\nوضعیت: {status}\nزبان‌ها: {langs}\n\n{notes}",
    "changelog_btn_summarize_all": "🧠 خلاصهٔ همه ({count})",
    "changelog_summarizing": "⏳ در حال خلاصه‌کردن {count} تغییرلاگ با LLM…",
    "changelog_summary_ready": "🧠 خلاصهٔ ترکیبی {count} تغییرلاگ:\n\n{notes}\n\nبرای ترجمه به هر زبان، «بررسی و ارسال» را بزنید. پس از ارسال به هر زبانی، تغییرلاگ‌های ادغام‌شده ارسال‌شده علامت می‌خورند.",
    "changelog_btn_summary_send": "📣 بررسی و ارسال",
    "changelog_summary_failed": "خلاصه‌کردن تغییرلاگ‌ها با LLM ممکن نشد. چیزی تغییر نکرد.",
    "changelog_summary_expired": "این خلاصه منقضی شده است. فهرست ردشده‌ها را باز کنید و دوباره خلاصه کنید.",
    "changelog_btn_skipped_send": "📣 ارسال",
    "changelog_btn_skipped_delete": "🗑 حذف",
    "changelog_btn_skipped_back": "⬅️ بازگشت",
    "changelog_skipped_deleted": "تغییرلاگ ردشده حذف شد.",
    "changelog_skipped_not_found": "تغییرلاگ ردشده پیدا نشد.",
    "changelog_skipped_langs_all": "همه زبان‌ها",
    "changelog_skipped_status_skipped": "ردشده",
    "changelog_skipped_status_partial": "ارسال نیمه‌کاره",
    "changelog_skipped_reminder": "📌 {count} تغییرلاگ ردشده دارید. برای ارسال، از مدیریت ← تغییرلاگ استفاده کنید.",
    "changelog_manual_intro": (
        "یادداشتی در CHANGELOG_PENDING.md نیست.\n"
        "«تغییر‌لاگ جدید» را بزن، یا در فایل repo یادداشت بگذار و ری‌استارت کن."
    ),
    "changelog_manual_prompt": (
        "یادداشت‌های تغییر‌لاگ را در پیام بعدی بفرست.\n"
        "انگلیسی هم اشکالی ندارد — LLM برای هر زبان محلی‌سازی می‌کند.\n"
        "قبل از ارسال، برای هر زبان یک کارت بررسی می‌گیری."
    ),
    "changelog_manual_empty": "پیام خالی بود — متن تغییر‌لاگ را بفرست.",
    "changelog_pending_admin_header": "تغییر‌لاگ در صف (از CHANGELOG_PENDING.md):",

    # --- user music submissions ---
    "usub_prompt_audio": "فایل صوتی یا MP3 را بفرست.",
    "usub_prompt_title": "نام آهنگ؟",
    "usub_prompt_artist": "نام هنرمند؟",
    "usub_prompt_genre": "ژانر را انتخاب کن:",
    "usub_prompt_genre_other": "ژانر را بنویس:",
    "usub_prompt_artwork": "کاور (عکس یا فایل تصویر) را بفرست.",
    "usub_submitted": "✅ برای بررسی ثبت شد: {title} — {artist}",
    "usub_quota_max_pending": "۳ آهنگ در صف بررسی داری. یکی را لغو کن یا منتظر ادمین بمان.",
    "usub_quota_daily": "روزی حداکثر ۳ ارسال. فردا دوباره امتحان کن.",
    "usub_bad_audio": "این فایل قابل استفاده نبود. MP3 یا فرمت صوتی دیگر بفرست.",
    "usub_audio_too_large": "فایل خیلی بزرگ است (حداکثر {max_mb} مگابایت).",
    "usub_bad_artwork": "عکس کاور بفرست.",
    "usub_title_invalid": "نام آهنگ باید ۱ تا ۲۰۰ کاراکتر باشد.",
    "usub_artist_invalid": "نام هنرمند باید ۱ تا ۲۰۰ کاراکتر باشد.",
    "usub_genre_invalid": "ژانر باید ۱ تا ۸۰ کاراکتر باشد.",
    "usub_session_expired": "زمان آپلود تمام شد — از منو دوباره شروع کن.",
    "usub_meta_confirm": "این آهنگ به کتابخانه اضافه شود؟\n🎵 {title}\n👤 {artist}",
    "usub_btn_meta_ok": "✅ درست است",
    "usub_btn_meta_edit": "✏️ ویرایش مشخصات",
    "usub_btn_use_file_cover": "🖼 استفاده از کاور فایل",
    "usub_not_found": "ثبت پیدا نشد.",
    "usub_withdrawn": "لغو شد — بررسی نمی‌شود.",
    "usub_no_artwork": "کاوری ذخیره نشده.",
    "usub_my_header": "📋 آهنگ‌های ارسالی تو",
    "usub_my_empty": "هنوز چیزی نیست.",
    "usub_my_line": "• {title} — {artist} ({status})",
    "usub_detail": "🎵 {title}\n👤 {artist}\n🎼 {genre}\n📌 {status}",
    "usub_btn_submit": "📤 ارسال دیگر",
    "usub_btn_my_list": "📋 آپلودهای من",
    "usub_btn_withdraw": "🗑 لغو",
    "usub_status_pending": "در انتظار بررسی",
    "usub_status_approved": "تأیید شده",
    "usub_status_rejected": "رد شده",
    "usub_status_withdrawn": "لغو شده",
    "usub_genre_pop": "پاپ",
    "usub_genre_rock": "راک",
    "usub_genre_hiphop": "هیپ‌هاپ",
    "usub_genre_electronic": "الکترونیک",
    "usub_genre_classical": "کلاسیک",
    "usub_genre_jazz": "جاز",
    "usub_genre_folk": "فولک",
    "usub_genre_metal": "متال",
    "usub_genre_rnb": "آراندبی",
    "usub_genre_other": "دیگر",
    "usub_admin_new": "🎵 ارسال جدید #{id}\n{title} — {artist}\nاز {user_id} {username}",
    "usub_admin_review": "بررسی",
    "usub_admin_queue_header": "موسیقی در انتظار ({count})",
    "usub_admin_queue_empty": "صف خالی است.",
    "usub_admin_queue_line": "#{id} {title} — {artist} ({user})",
    "usub_admin_detail": "ارسال #{id}\n{title} — {artist}\nژانر: {genre}\nوضعیت: {status}\nکاربر: {user_id} ({username})",
    "usub_admin_listen": "▶️ پخش",
    "usub_admin_artwork": "🖼 کاور",
    "usub_admin_approve": "✅ تأیید",
    "usub_admin_reject": "❌ رد",
    "usub_admin_back_queue": "📋 صف",
    "usub_admin_approved_ok": "تأیید شد #{id} — در جستجو فعال است.",
    "usub_admin_reject_prompt": "دلیل را انتخاب کن یا پیام کوتاه بفرست:",
    "usub_admin_rejected_ok": "رد شد #{id}.",
    "usub_reject_low_quality": "کیفیت پایین",
    "usub_reject_rights": "حقوق / کپی‌رایت",
    "usub_reject_metadata": "اطلاعات اشتباه",
    "usub_approved_user": "✅ آهنگ «{title}» تأیید شد — همه می‌توانند جستجو و دانلود کنند.",
    "usub_approved_user_bonus": "✅ آهنگ «{title}» تأیید شد.\n+{bonus} دانلود اضافه برای امروز ({used}/{limit}).",
    "usub_rejected_user": "ارسال «{title}» تأیید نشد.\nدلیل: {reason}",

    # --- language selection ---
    "lang_choose": "🌐 زبان ربات را انتخاب کن:",
    "lang_set": "✅ زبان روی {lang_name} تنظیم شد.",
    "lang_name_fa": "فارسی",
    "lang_name_en": "English",
    "lang_name_fr": "Français",
    "lang_name_es": "Español",
    "lang_name_ru": "Русский",
    "lang_name_it": "Italiano",

    # --- admin ops ---
    'cmd_mix': 'میکس هفتگی شخصی',
    'cmd_gift': 'هدیه دادن پریمیوم به دوست',
    'cmd_terms': 'شرایط و بازپرداخت',
    'cmd_paysupport': 'کمک برای پرداخت',
    'cmd_payments': 'فهرست پرداخت\u200cهای Stars',
    'cmd_refund': 'بازپرداخت یک پرداخت Stars',
    'menu_mix': '🎧 میکس هفتگی',
    'menu_gift': '🎁 هدیه پریمیوم',
    'help_new_features': 'جدید:\n• ویس یا ویدیو بفرست تا اسم آهنگ را بگویم\n• /mix — هر هفته یک میکس شخصی\n• /gift — پریمیوم را به دوستت هدیه بده\n• دکمهٔ «نسخهٔ اشتباه؟» زیر هر آهنگ نسخه\u200cهای دیگر را نشان می\u200cدهد',
    'btn_wrong_version': '🔀 نسخهٔ اشتباه؟',
    'alt_searching': 'دارم دنبال نسخه\u200cهای دیگر می\u200cگردم…',
    'alt_header': 'نسخه\u200cهای دیگر «{title}». یکی را انتخاب کن. اولین جایگزینی رایگان است.',
    'alt_none': 'نسخهٔ دیگری از این آهنگ پیدا نکردم.',
    'recog_working': '🎧 دارم گوش می\u200cدهم…',
    'recog_found': '🎵 به نظر این آهنگ است:\n{title} — {artist}',
    'recog_not_found': 'آهنگی در این کلیپ تشخیص ندادم. ۱۰ تا ۲۰ ثانیه با صدای مزاحم کمتر امتحان کن.',
    'recog_too_large': 'این فایل خیلی بزرگ است. لطفاً کلیپی کمتر از ۲۰ مگابایت بفرست.',
    'recog_rate_limited': 'این ساعت آهنگ\u200cهای زیادی را شناسایی کردی. کمی بعد دوباره امتحان کن.',
    'recog_unavailable': 'تشخیص آهنگ الان در دسترس نیست. لطفاً بعداً دوباره امتحان کن.',
    'btn_recog_download': '⬇️ دانلود',
    'mix_status_on': '🎧 میکس هفتگی\u200cات روشن است. هر هفته پیشنهادهای شخصی و آثار تازهٔ هنرمندانی که دنبال می\u200cکنی را می\u200cفرستم.',
    'mix_status_off': '🎧 بر اساس دانلودهایت پیشنهاد شخصی بگیر: هر روز ۵ آهنگ، یا هفته\u200cای یک میکس همراه آثار تازهٔ هنرمندانی که دنبال می\u200cکنی.',
    'btn_mix_on': 'روشن کردن میکس هفتگی',
    'btn_mix_off': 'خاموش کردن میکس',
    'mix_enabled': '✅ میکس هفتگی روشن شد. اولین میکس در راه است.',
    'mix_disabled': 'میکس خاموش شد.',
    'mix_header': '🎧 میکس هفتگی تو',
    'mix_new_releases': '🆕 تازه از هنرمندانی که دنبال می\u200cکنی:',
    'btn_mix_daily': '📅 پیشنهاد روزانه',
    'btn_mix_weekly': '🗓 میکس هفتگی',
    'mix_status_daily': '🎧 پیشنهاد روزانه روشن است. هر روز ۵ آهنگ بر اساس دانلودهای اخیرت برایت می\u200cفرستم.',
    'mix_set_daily': '✅ پیشنهاد روزانه روشن شد: هر روز ۵ آهنگ تازه بر اساس دانلودهای اخیرت.',
    'mix_set_weekly': '✅ میکس هفتگی روشن شد: هفته\u200cای یک بار پیشنهادهای شخصی و آثار تازه.',
    'mix_header_daily': '🎧 ۵ پیشنهاد امروز برای تو',
    'mix_feedback_like': '👍 باشه، بیشتر از این جنس می\u200cفرستم.',
    'mix_feedback_dislike': '👎 باشه، آهنگ\u200cهای این\u200cشکلی را رد می\u200cکنم.',
    'gift_intro': '🎁 برای دوستت پریمیوم بخر. لینکی می\u200cگیری که برایش بفرستی و با باز کردنش فعال می\u200cشود. لازم نیست قبلاً از ربات استفاده کرده باشد.',
    'btn_gift_menu': '🎁 هدیه دادن پریمیوم به دوست',
    'btn_gift_weekly': '🎁 هدیهٔ ۷ روزه — {stars}⭐',
    'btn_gift_monthly': '🎁 هدیهٔ ۳۰ روزه — {stars}⭐',
    'gift_bought': '🎁 هدیهٔ {days} روزه\u200cات آماده است. این لینک را برای دوستت بفرست. فقط یک بار کار می\u200cکند:\n{link}',
    'btn_gift_share': '📤 فرستادن برای دوست',
    'gift_share_text': 'یک هدیهٔ پریمیوم برای تو در HiiT Radio 🎁',
    'gift_invalid': 'این لینک هدیه معتبر نیست یا بازپرداخت شده.',
    'gift_already_used': 'این هدیه قبلاً استفاده شده.',
    'gift_redeemed_buyer': '🎁 هدیه\u200cات همین الان استفاده شد.',
    'gift_revoked_recipient': 'خریدار، هدیهٔ پریمیومی را که فعال کرده بودی بازپرداخت کرد، پس این هدیه حذف شد.',
    'payment_delayed': 'پرداختت انجام شد ولی تحویلش با تأخیر روبه\u200cرو شده. تا یک ساعت خودکار اعمال می\u200cشود. اگر نشد از /paysupport استفاده کن.',
    'payment_refunded_user': '↩️ پرداختت بازپرداخت شد و خرید حذف شد.',
    'premium_policy_note': 'بستهٔ روزانه نیمه\u200cشب به وقت تهران تمام می\u200cشود. شرایط: /terms · کمک برای پرداخت: /paysupport',
    'terms_text': 'شرایط خرید\n\n• خریدها دیجیتال هستند و با Telegram Stars پرداخت می\u200cشوند.\n• بستهٔ روزانه فقط برای همان روز دانلود اضافه می\u200cکند. دانلودهای استفاده\u200cنشده نیمه\u200cشب به وقت تهران تمام می\u200cشوند.\n• پریمیوم به تعداد روزهای نوشته\u200cشده فعال است. لینک هدیه یک بار کار می\u200cکند و با باز شدن فعال می\u200cشود.\n• بازپرداخت: درخواستت را با /paysupport بفرست. هر درخواست را ادمین بررسی می\u200cکند. بازپرداخت، خرید را حذف می\u200cکند، حتی هدیه\u200cای که استفاده شده.\n• ویس و ویدیویی که برای تشخیص آهنگ می\u200cفرستی به یک سرویس تشخیص آهنگ بیرونی داده می\u200cشود و این ربات آن را نگه نمی\u200cدارد.\n• این سرویس به سرویس\u200cهای بیرونی وابسته است و ممکن است تغییر کند یا قطع شود.',
    'paysupport_intro': 'در پیام بعدی بگو چه مشکلی در پرداختت پیش آمده.\n\nپرداخت\u200cهای اخیرت:\n{payments}',
    'paysupport_none': 'چیزی ثبت نشده.',
    'prompt_paysupport': 'بگو چه مشکلی در پرداختت پیش آمده.',
    'paysupport_sent': '✅ برای ادمین فرستاده شد. جواب همین\u200cجا می\u200cآید.',
    'vip_evt_payments_reconciled': 'تطبیق پرداخت\u200cهای Stars',
    'vip_fld_applied': 'پرداخت\u200cهای اعمال\u200cشده',
    'vip_fld_refunded': 'بازپرداخت\u200cهای اعمال\u200cشده',
    "creds_header": "وضعیت اعتبارنامه‌ها:",
    "creds_yt_section": "▶ یوتیوب (دانلود صدا — همه لینک‌ها)",
    "creds_yt_anon": "  ✓ دانلودها بدون کوکی انجام می‌شوند",
    "creds_yt_fallback_file": "  • جایگزین در صورت رد شدن از سوی یوتیوب: {path}",
    "creds_yt_fallback_browser": "  • جایگزین در صورت رد شدن از سوی یوتیوب: مرورگر {browser}",
    "creds_yt_blocked_hint": "    → شاید یوتیوب این IP را مسدود کرده — SETUP_CREDENTIALS.md را ببین",
    "creds_result_fail": "نتیجه: یوتیوب هنوز آماده نیست — جزئیات تست بالا را ببین.",
    "creds_yt_live_ok": "  ✓ تست زنده: {detail}",
    "creds_yt_live_fail": "  ✗ تست زنده: {detail}",
    "creds_spotify_section": "▶ اسپاتیفای API (فقط متادیتا — دانلود از یوتیوب)",
    "creds_spotify_ok": "  ✓ SPOTIFY_CLIENT_ID / SECRET در .env هستند",
    "creds_spotify_embed_note": "  (در صورت خطای ۴۰۳، از embed برای ترک/آلبوم/پلی‌لیست استفاده می‌شود)",
    "creds_spotify_missing": "  ✗ CLIENT_ID/SECRET ناقص — برای لینک اسپاتیفای از embed استفاده می‌شود",
    "creds_result_ok": "نتیجه: یوتیوب آمادهٔ دانلود است.",
    "admin_stats_users": "کاربران: {count}",
    "admin_stats_downloads": "دانلودها: {count}",
    "admin_stats_cache_rate": "نرخ برخورد کش: {pct} ({cached}/{total})",
    "admin_stats_top_artists": "پربازدیدترین هنرمندان:",
    "admin_stats_top_songs": "پربازدیدترین آهنگ‌ها:",
    "admin_stats_platforms": "پلتفرم‌ها:",
    "admin_stats_skipped_changelog": "تغییرلاگ‌های ردشده (DB): {count}",
    "admin_stats_error_reports": "گزارش‌های کاربر (ثبت‌شده): {count}",
    "admin_stats_footer": "گزارش کامل: /report  ·  گزارش کاربران: /reports",
    "admin_channelid_in_channel": "شناسه چت: `{chat_id}`\n\nدر .env:\nVIP_LOG_CHANNEL_ID={chat_id}",
    "admin_channelid_chat_id": "شناسه چت: `{chat_id}`",
    "admin_channelid_type": "نوع: {chat_type}",
    "admin_channelid_title": "عنوان: {title}",
    "admin_channelid_username": "یوزرنیم: @{username}",
    "admin_channelid_env_hint": "\nدر .env قرار بده:\nVIP_LOG_CHANNEL_ID={chat_id}",
    "admin_vip_startup_broken": (
        "⚠️ لاگ VIP کار نمی‌کند.\n"
        "ربات را ادمین کانال خصوصی کن، VIP_LOG_CHANNEL_ID را در .env بگذار، "
        "و /viplogtest را بزن."
    ),
    "admin_vip_env_missing": "VIP_LOG_CHANNEL_ID در .env تنظیم نشده",
    "admin_vip_not_admin": "ربات ادمین کانال نیست",
    "admin_vip_no_post": "ربات اجازه ارسال پیام در کانال را ندارد",
    "admin_vip_not_member": "ربات عضو چت نیست (وضعیت: {status})",
    "admin_vip_test_title": "تست لاگ VIP",
    "admin_vip_test_channel": "کانال: {title}",
    "admin_vip_test_id": "شناسه: {chat_id}",
    "admin_vip_send_failed": "ارسال پیام ناموفق بود — لاگ سرور را بررسی کن",
    "admin_vip_test_ok": "پیام تست به {title} ارسال شد (id={chat_id})",
    "admin_vip_forbidden_hint": (
        "{error}. ربات را ادمین کانال کن با اجازه ارسال پیام. "
        "شناسه باید عددی باشد (مثلاً -1001234567890)."
    ),
    "admin_vip_status_disabled": (
        "لاگ VIP غیرفعال است.\n\n"
        "۱. ربات را ادمین کانال خصوصی کن (با اجازه ارسال پیام)\n"
        "۲. در کانال /channelid@HiiTRadioBot بزن یا یک پست را فوروارد کن\n"
        "۳. در .env بگذار:\nVIP_LOG_CHANNEL_ID=-100xxxxxxxxxx\n"
        "۴. ربات را ری‌استارت کن\n\n"
        "برای تست: /viplogtest"
    ),
    "admin_vip_status_enabled": (
        "VIP_LOG_CHANNEL_ID={channel}\n"
        "شناسه پردازش‌شده: {parsed}\n\n"
        "برای تست ارسال: /viplogtest"
    ),
    "vip_log_user_fmt": "شناسه={user_id}",
    "vip_evt_startup": "راه‌اندازی ربات",
    "vip_evt_shutdown": "خاموش شدن ربات",
    "vip_evt_gate_denied": "مسدود — عضو کانال نیست",
    "vip_evt_rate_limit": "محدودیت نرخ",
    "vip_evt_dl_start": "شروع دانلود",
    "vip_evt_cache_hit": "برخورد کش",
    "vip_evt_request": "درخواست",
    "vip_evt_dl_ok": "دانلود موفق",
    "vip_evt_dl_fail": "دانلود ناموفق",
    "vip_evt_error": "خطا",
    "vip_evt_user_report": "گزارش خطا — کاربر",
    "vip_evt_pl_start": "شروع پلی‌لیست",
    "vip_evt_pl_track": "پلی‌لیست — آهنگ",
    "vip_evt_pl_done": "پایان پلی‌لیست",
    "vip_evt_broadcast": "پیام همگانی",
    "vip_evt_cookie_health": "سلامت کوکی یوتیوب",
    "vip_evt_button": "دکمه",
    "vip_evt_inline": "اینلاین",
    "vip_evt_command": "دستور",
    "vip_evt_message": "پیام",
    "vip_evt_channel_post": "پست کانال",
    "vip_evt_update": "به‌روزرسانی",
    "vip_fld_user": "کاربر",
    "vip_fld_chat": "چت",
    "vip_fld_data": "داده",
    "vip_fld_search": "جستجو",
    "vip_fld_text": "متن",
    "vip_fld_kind": "نوع",
    "vip_fld_gate": "گیت",
    "vip_fld_vip_log": "لاگ VIP",
    "vip_fld_youtube": "یوتیوب",
    "vip_fld_wait": "انتظار",
    "vip_fld_song": "آهنگ",
    "vip_fld_artist": "هنرمند",
    "vip_fld_source": "منبع",
    "vip_fld_platform": "پلتفرم",
    "vip_fld_cached": "کش",
    "vip_fld_playlist": "پلی‌لیست",
    "vip_fld_reason": "دلیل",
    "vip_fld_message": "پیام",
    "vip_fld_detail": "جزئیات",
    "vip_fld_error_kind": "نوع",
    "vip_fld_error_code": "کد",
    "vip_fld_collection": "مجموعه",
    "vip_fld_count": "تعداد",
    "vip_fld_progress": "پیشرفت",
    "vip_fld_status": "وضعیت",
    "vip_fld_sent": "ارسال‌شده",
    "vip_fld_failed": "ناموفق",
    "vip_fld_stop_reason": "دلیل توقف",
    "vip_fld_health": "وضعیت",
    "vip_fld_channel": "کانال",
    "vip_val_yes": "بله",
    "vip_val_no": "خیر",
    "vip_val_healthy": "سالم",
    "vip_val_unhealthy": "ناسالم",
    "vip_cookie_alert_detail": (
        "کوکی یوتیوب نامعتبر یا منقضی است. cookies.txt را با نشست لاگین‌شده تازه "
        "اکسپورت کن (SID / __Secure-*PSID غیرخالی)."
    ),
    "vip_fld_removed": "حذف‌شده",
    "vip_evt_job_cancel": "لغو کار کاربر",
    "vip_evt_cache_sweep": "پاکسازی کش",
    "vip_evt_cache_sweep_fallback": "پاکسازی کش (fallback)",
    "vip_evt_cache_sweep_startup": "پاکسازی کش (startup)",
    "vip_evt_progress": "وضعیت",
    "vip_fld_label": "برچسب",
}
