"""Russian (ru) locale strings for the HiiT Radio bot."""

STRINGS = {
    # --- generic ---
    "unknown": "Неизвестно",

    # --- platforms ---
    "platform_spotify": "Spotify",
    "platform_apple": "Apple Music",
    "platform_youtube": "YouTube",
    "platform_soundcloud": "SoundCloud",
    "platform_deezer": "Deezer",
    "platform_shazam": "Shazam",
    "platform_cache": "Кэш",
    "platform_community": "Сообщество",

    # --- download buttons ---
    "btn_redownload": "🔄 Скачать снова: {label}",
    "btn_download_indexed": "{index}. Скачать «{label}»",
    "btn_download": "Скачать «{label}»",

    # --- start / help / about ---
    "start_friend_name": "дорогой друг",
    "start_text": (
        "Привет, {name}! 🎶\n\n"
        "Добро пожаловать в HiiT Radio — бот для скачивания музыки без ограничений!\n\n"
        "Просто пришли ссылку на трек, альбом или плейлист "
        "(Spotify · Apple Music · Deezer · Shazam · YouTube · SoundCloud) "
        "или напиши название песни — остальное сделаю я.\n\n"
        "Начни с кнопок ниже 👇"
    ),
    "cmd_start": "Главное меню",
    "cmd_search": "Поиск трека",
    "cmd_artist": "Страница артиста",
    "cmd_follow": "Подписаться на артиста",
    "cmd_following": "Подписки",
    "cmd_history": "История загрузок",
    "cmd_liked": "Избранное",
    "cmd_top": "Популярное",
    "cmd_discover": "Рекомендации",
    "cmd_quality": "Качество звука",
    "cmd_premium": "Статус Premium",
    "cmd_invite": "Пригласить друга",
    "cmd_submit": "Отправить свой трек",
    "cmd_uploads": "Ваши загрузки",
    "cmd_support": "Поддержка",
    "cmd_lang": "Сменить язык",
    "cmd_help": "Справка",
    "cmd_aboutme": "О HiiT Radio",
    "cmd_stop": "Отменить загрузку",
    "cmd_admin": "Панель админа",
    "cmd_stats": "Статистика",
    "cmd_report": "Дашборд",
    "cmd_reports": "Жалобы пользователей",
    "cmd_users": "Список пользователей",
    "cmd_user": "Карточка пользователя",
    "cmd_export": "Экспорт БД",
    "cmd_cookies": "Cookies YouTube",
    "cmd_creds": "Статус учётных данных",
    "cmd_broadcast": "Рассылка",
    "cmd_grant": "Выдать Premium",
    "cmd_topup": "Пополнить лимит",
    "cmd_supportend": "Завершить поддержку",

    "help_text": (
        "Как этим пользоваться?\n\n"
        "1. Пришли ссылку на трек, альбом или плейлист\n"
        "   (Spotify · Apple Music · Deezer · Shazam · YouTube · SoundCloud)\n"
        "2. Или напиши название песни и исполнителя\n"
        "3. Кнопки ниже — поиск, артисты, качество и другое\n"
        "4. Или инлайн: {bot_inline} название трека — в любом чате\n\n"
        "Бесплатный дневной лимит: 10 загрузок "
        "(премиум: {premium_daily_limit}).\n"
        "Отправь /stop в любой момент, чтобы остановить загрузку."
    ),
    "aboutme_text": (
        "🎙 О HiiT Radio\n"
        "\n"
        "Этого бота сделал я, {developer_name}, чтобы тебе было проще скачивать музыку.\n"
        "\n"
        "📻 Канал: {channel}{developer_line}\n"
        "\n"
        "Что он умеет?\n"
        "• Ссылки Spotify / Apple / Deezer / Shazam / YouTube / SoundCloud\n"
        "• Поиск и артисты через кнопки меню\n"
        "• Качество звука из меню\n"
        "• Персональные рекомендации из «Рекомендации»\n"
        "\n"
        "Есть идея или нашёл баг? Напиши мне — буду рад 😊"
    ),
    "aboutme_developer_line": "\n💬 Разработчик: {username}",

    # --- history ---
    "history_empty": (
        "Ты пока ничего не скачивал — пришли трек, и он появится здесь 🎧"
    ),
    "history_header": "📜 Твои последние загрузки:\n",

    # --- discover ---
    "discover_empty_history": (
        "Для персональных рекомендаций скачай сначала несколько треков — "
        "потом нажми /discover 🎧"
    ),
    "discover_not_configured": (
        "Умные рекомендации пока недоступны.\nПопробуй чуть позже."
    ),
    "discover_preparing": "⏳ Подбираю для тебя музыку...",
    "discover_llm_phase": "Думаю над твоим вкусом...",
    "discover_resolve_phase": "Ищу треки ({done}/{total})...",
    "discover_llm_error": (
        "Сейчас не получилось подобрать рекомендации — попробуй чуть позже 🙏"
    ),
    "discover_no_results": "Пока новых рекомендаций нет — попробуй позже.",
    "discover_header": "🎧 Подборка для тебя:\n",

    # --- cancel / jobs ---
    "cancel_ok": "⏹ Запрос на остановку принят — текущая задача скоро остановится.",
    "cancel_ok_many": (
        "⏹ Запрос на остановку принят для {count} задач — они скоро остановятся."
    ),
    "cancel_no_job": "Сейчас у тебя нет активных задач.",
    "too_many_jobs": (
        "Нельзя запускать больше {limit} задач одновременно.\n"
        "Дождись завершения или останови их командой /stop."
    ),
    "download_cancelled": "Остановлено.",
    "work_cancelled": "Задача отменена.",

    # --- preview ---
    "preview_caption": "🎧 30-секундный отрывок",
    "preview_caption_title": "🎧 30-секундный отрывок\n{title}",
    "preview_caption_full": "🎧 30-секундный отрывок\n{title} — {artist}",

    # --- quota / tiers ---
    "rate_limit": (
        "Пока лимит загрузок достигнут — возвращайся через {minutes} минут 🙏"
    ),
    "tier_free": "Бесплатный",
    "tier_premium": "Премиум",
    "tier_unlimited": "Без ограничений",
    "quota_exceeded": (
        "Ты достиг дневного лимита загрузок ({used}/{limit}) — тариф: {tier}.\n"
        "Можно поднять сегодняшний лимит с помощью Telegram Stars, "
        "оформить премиум или пригласить 3 друзей."
    ),

    # --- premium status ---
    "premium_status_title": "⭐ Статус подписки",
    "premium_plan": "Тариф: {tier}",
    "premium_expires": "Истекает: {expires}",
    "premium_limit_unlimited": "Лимит на сегодня: без ограничений",
    "premium_limit_today": "Загрузок сегодня: {used}/{limit}",
    "premium_day": "Дата: {day}",
    "premium_footer": (
        "Дневной пропуск: +{topup} загрузок | "
        "Премиум на неделю/месяц: {premium_daily} в день"
    ),

    # --- invite / referral ---
    "invite_status": (
        "🎁 Пригласи друга\n"
        "Прогресс: {toward}/{needed} (всего подтверждено: {credited})\n"
        "Ожидают подписки на канал: {pending}\n\n"
        "За каждые 3 новых друга, которые придут по твоей ссылке и подпишутся "
        "на канал, ты получаешь +{topup} загрузок на сегодня.\n\n"
        "Ссылка-приглашение:\n{link}"
    ),
    "referral_topup_granted": (
        "🎉 Три приглашения выполнены — +{amount} загрузок добавлено на сегодня.\n"
        "Посмотри следующую цель через /invite."
    ),

    # --- payments ---
    "payment_failed": "Платёж не прошёл — попробуй снова через /premium.",
    "payment_already_processed": "Этот платёж уже применён.",
    "payment_bonus_ok": "✅ +{amount} загрузок активировано на сегодня ({day}).",
    "payment_premium_ok": "✅ Подписка {tier} активна до {expires}.",
    "btn_buy_daypass": "🔓 +{amount} загрузок сегодня — {stars}⭐",
    "btn_buy_weekly": "⭐ Премиум на 7 дней — {stars}⭐",
    "btn_buy_monthly": "⭐ Премиум на 30 дней — {stars}⭐",
    "btn_invite": "🎁 Пригласить друга",

    # --- admin grants ---
    "grant_ok": "✅ Пользователь {user_id}: {tier} до {expires}",
    "topup_ok": "✅ Пользователь {user_id}: +{amount} на {day}",
    "grant_user_notice": (
        "🎁 Тебе начислили {days} дн. {tier} до {expires}.\n"
        "Отправь трек, когда захочешь."
    ),
    "topup_user_notice": (
        "🎁 На сегодня ({day}) добавлено +{amount} загрузок."
    ),
    "grant_notify_failed": (
        "⚠️ Не удалось написать пользователю — возможно, он ещё не нажал Start."
    ),

    # --- download flow ---
    "searching": "⏳ Ищу твой трек...",
    "downloading": "⏳ Скачиваю...",
    "metadata_not_found": (
        "Ничего не нашлось — пришли ссылку или название трека снова 🙏"
    ),
    "not_music_query": (
        "Это не похоже на название трека — пришли ссылку на музыку "
        "или «исполнитель - трек»"
    ),
    "collection_not_found": (
        "Не смог распознать этот альбом или плейлист — проверь ссылку и пришли снова."
    ),
    "send_failed": "Не удалось отправить трек — попробуй ещё раз 🙏",
    "download_not_found": (
        "Полная версия не найдена — возможно, стоит поискать под другим названием."
    ),
    "download_not_available": (
        "Этого трека пока нет в наших источниках. Если есть ссылка на YouTube или SoundCloud — отправь её напрямую."
    ),
    "download_fail_network": "Проблема с подключением — попробуй снова через минуту.",
    "download_fail_bot_check": (
        "Сейчас скачать не получилось — попробуй чуть позже или пришли другое название."
    ),
    "download_fail_timeout": "Загрузка затянулась и прервалась — попробуй ещё раз 🙏",
    "download_fail_invalid": (
        "Файл скачался некорректно — попробуй другую ссылку или название."
    ),
    "record_not_found": "Эта запись не найдена в истории.",
    "songs_not_found": "Треков не найдено — попробуй другое название.",

    # --- similar ---
    "similar_preparing": "⏳ Ищу похожие треки...",
    "similar_llm_phase": "Подбираю похожие треки...",
    "similar_resolve_phase": "Готовлю список ({done}/{total})...",
    "similar_header": "🎧 Похоже на «{title}»:\n",
    "similar_header_with_artist": "🎧 Похоже на «{title} — {artist}»:\n",
    "similar_not_found": "Похожих треков не нашлось — попробуй позже.",
    "nearby_header": "🎧 Рядом с «{title}» — выбери один:\n",
    "nearby_header_with_artist": "🎧 Рядом с «{title} — {artist}» — выбери один:\n",

    # --- favorites ---
    "liked_empty": "Ты пока ничего не добавил в избранное ❤️",
    "liked_header": "❤️ Твоё избранное:\n",
    "favorite_added": "Добавлено в избранное: {title}",
    "favorite_removed": "Удалено из избранного: {title}",
    "favorite_missing": "Этот трек не найден для добавления в избранное.",

    # --- top ---
    "top_header": "🏆 Самое популярное ({period}):\n",
    "top_empty": "Для этого периода статистики пока нет.",
    "top_artists_header": "🎤 Топ исполнителей ({period}):\n",
    "chart_stats": "· пик #{peak} · недель: {weeks}",
    "chart_legend": "▲▼ изменение к прошлому периоду · 🆕 новинка",
    "chart_tab_songs": "🎵 Песни",
    "chart_tab_artists": "🎤 Исполнители",
    "top_period_day": "24 часа",
    "top_period_week": "неделя",
    "top_period_all": "всё время",
    "cmd_new": "Новинки",
    "menu_new_releases": "🆕 Новинки",
    "new_releases_header": "🆕 Новинки (за {days} дней) от отслеживаемых и самых популярных на этой неделе артистов:",
    "new_releases_loading": "⏳ Собираю новинки… попробуйте /new через минуту.",
    "new_releases_empty": "За последние {days} дней новинок от отслеживаемых или популярных артистов нет. Подпишитесь на артистов через /follow, чтобы видеть их здесь.",

    # --- lyrics / artwork ---
    "lyrics_not_found": "Текст этой песни не найден.",
    "lyrics_header": "📝 {title}\n\n",
    "lyrics_header_with_artist": "📝 {title} — {artist}\n\n",
    "artwork_not_found": "Обложка этого трека не найдена.",
    "artwork_sending": "Готовлю обложку...",

    # --- picks / inline ---
    "pick_expired": "Этот выбор устарел — выполни поиск заново.",
    "pick_expired_short": "Этот выбор устарел — попробуй снова.",
    "more_by_artist": "🎵 Больше треков {artist}:\n",
    "inline_description": "{artist} — нажми, чтобы скачать",

    # --- channel gate ---
    "gate_denied": (
        "Чтобы пользоваться ботом, сначала подпишись на канал @{channel} 🙏\n\n"
        "https://t.me/{channel}\n\n"
        "После подписки попробуй снова."
    ),
    "gate_alert": "Сначала подпишись на канал.",

    # --- playlists ---
    "playlist_empty": "В этой подборке треков не нашлось.",
    "playlist_default_name": "Плейлист",
    "playlist_start": (
        "📋 Начинаю загрузку: {name}\n"
        "Количество: {total} треков\n\n"
        "/stop — остановить текущую задачу"
    ),
    "playlist_capped": (
        "В этом плейлисте {original} треков. Отправлю только первые {limit}."
    ),
    "playlist_cancelled": "Остановлено. Отправлено: {sent}/{total}",
    "playlist_rate_limited": (
        "Ограничение частоты ({minutes} минут). Отправлено: {sent}/{total}"
    ),
    "playlist_summary": "Отправлено: {sent}/{total}",
    "playlist_summary_failed": "Отправлено: {sent}/{total} | Неудачно: {failed}",
    "playlist_zip_sending": "📦 Собираю ZIP ({count} треков) — {name}...",
    "playlist_zip_caption": "📦 {name} — {count} треков",

    # --- progress ---
    "progress_update": "📥 {label} {bar} {pct}%{counter}{detail_line}{eta_line}",
    "progress_counter": " — трек {current} из {total}",
    "progress_eta": "\n⏳ примерно {m}:{s:02d}",
    "progress_done": "✅ {label} завершено.",
    "progress_done_with_summary": "✅ {label} завершено.\n{summary}",
    "progress_fail": "❌ {label} не удалось.",
    "progress_fail_with_reason": "❌ {label} не удалось.\n{reason}",
    "progress_label_track": "Трек",
    "progress_label_download": "Загрузка",
    "progress_label_playlist": "Плейлист",
    "progress_label_similar": "Похожие",
    "progress_label_lyrics": "Текст",
    "progress_label_discover": "Подборка",
    "progress_searching": "Ищу...",
    "progress_searching_n": "Ищу ({current}/{total})...",
    "progress_downloading": "Скачиваю...",
    "progress_downloading_audio": "Скачиваю аудио...",
    "progress_preparing_link": "Готовлю ссылку...",
    "progress_starting_download": "Начинаю загрузку...",
    "progress_tagging": "Теги и обложка...",
    "progress_sending": "Отправляю в Telegram...",
    "progress_ready": "Готово",
    "progress_cache_fast": "Быстрая отправка из кэша...",
    "progress_ready_send": "Готово к отправке в Telegram...",
    "progress_search_download": "Ищу и скачиваю...",
    "progress_preparing": "Подготовка...",
    "progress_fetching_lyrics": "Получаю текст песни...",

    # --- error reporting ---
    "error_report_button": "📩 Сообщить в поддержку",
    "error_retry_button": "🔄 Повторить",
    "error_retrying": "🔄 Пробую снова...",
    "error_retry_unavailable": (
        "Повторить эту ошибку нельзя — пришли ссылку или название трека снова."
    ),
    "error_report_sent": "\n\n✅ Твоё сообщение отправлено. Спасибо!",
    "error_report_already_sent": "Об этой ошибке уже сообщили.",
    "error_report_rate_limited": "Лимит обращений — попробуй завтра.",

    # --- support chat ---
    "support_admin_prompt": (
        "Режим ответа включён — обращение #{report_id} (пользователь {user_id})\n"
        "Любое сообщение уйдёт напрямую пользователю.\n"
        "Завершить диалог: /supportend"
    ),
    "support_user_message": (
        "📩 Сообщение от поддержки HiiT Radio\n\n"
        "{admin_text}\n\n"
        "Чтобы ответить: /support текст сообщения"
    ),
    "support_user_opened": (
        "Поддержка связалась с тобой по твоему сообщению об ошибке.\n"
        "Для ответа используй /support — остальные сообщения по-прежнему "
        "работают для скачивания музыки."
    ),
    "support_user_closed": (
        "Диалог с поддержкой завершён. Если проблема осталась, напиши ещё раз."
    ),
    "support_no_thread": (
        "У тебя нет активного диалога с поддержкой.\n"
        "Сначала нажми кнопку «📩 Сообщить в поддержку» под сообщением об ошибке; "
        "после ответа поддержки сможешь писать через /support."
    ),
    "support_usage": (
        "Использование: /support текст сообщения\n"
        "Работает только если поддержка ответила на твоё сообщение об ошибке."
    ),
    "support_admin_usage": (
        "Ты администратор.\n"
        "• Нажми «Ответить» на сообщении об ошибке, затем любой текст "
        "уйдёт пользователю\n"
        "• Завершить: /supportend"
    ),
    "support_empty_message": "Пустое сообщение — напиши текст после /support.",
    "support_sent_admin": "✅ Сообщение отправлено пользователю {user_id}.",
    "support_sent_user": "✅ Твоё сообщение дошло до поддержки.",
    "support_forward_to_admin": (
        "💬 Ответ пользователя ({user_label}) — обращение #{report_id}\n\n{text}"
    ),
    "support_send_failed_blocked": (
        "Отправить не удалось — пользователь заблокировал бота."
    ),
    "support_send_failed": "Отправить не удалось — попробуй позже.",
    "support_thread_ended_admin": "Диалог #{thread_id} закрыт.",
    "support_thread_ended_no_open": "Открытых диалогов нет.",
    "support_reply_button": "💬 Ответить пользователю",
    "support_end_button": "⏹ Завершить диалог",
    "support_report_not_found": "Обращение не найдено или ещё не отправлено.",

    # --- cookies (admin) ---
    "cookies_status_title": "🍪 Состояние cookies YouTube",
    "cookies_state_ok": "в порядке",
    "cookies_state_bad": "неисправно",
    "cookies_status_state": "Состояние: {state}",
    "cookies_status_detail": "Подробности: {detail}",
    "cookies_status_path": "Путь: {path}",
    "cookies_status_updated": "Последнее обновление: {updated}",
    "cookies_status_footer": (
        "Чтобы обновить, пришли сюда файл cookies.txt документом "
        "(экспорт в формате Netscape из браузера, где выполнен вход на youtube.com)."
    ),
    "cookies_accepted": "✅ cookies.txt обновлён.\nПодробности: {detail}",
    "cookies_accepted_backup": "\nПредыдущая версия сохранена в cookies.txt.bak.",
    "cookies_rejected": (
        "❌ Этот файл cookies недействителен и не сохранён.\n"
        "Подробности: {detail}\n\n"
        "Сделай экспорт в формате Netscape заново, войдя на youtube.com."
    ),
    "cookies_too_large": "❌ Файл слишком большой (больше {limit_kb} КБ).",

    # --- track action buttons ---
    "btn_more_by_artist": "Больше треков",
    "btn_similar": "Похожие треки",
    "btn_lyrics": "Текст песни",
    "btn_artwork": "🖼 Обложка",
    "btn_report_track": "⚠️ Сообщить о проблеме",
    "track_report_sent": "✅ Спасибо — сообщение отправлено в поддержку.",
    "track_report_user_message": "Пользователь сообщил о проблеме с треком (неверный трек / не совпадает со ссылкой / другое).",
    "btn_favorite_add": "❤️ В избранное",
    "btn_favorite_remove": "💔 Убрать из избранного",

    # --- search ---
    "prompt_search": "🔍 Отправь название трека или исполнителя:",
    "prompt_artist": "🎙 Отправь имя исполнителя:",
    "prompt_follow": "🔔 Отправь имя исполнителя для подписки:",
    "prompt_support": "💬 Напиши сообщение в поддержку:",
    "prompt_cancelled": "⏹ Ввод отменён.",
    "search_usage": "Использование:\n/search название трека или исполнителя",
    "search_empty": "Ничего не нашлось — попробуй другой запрос.",
    "search_header": "🔍 Результаты поиска по «{query}»:",
    "search_hit_line": "{index}. [{kind}] {name}{sub}",
    "search_kind_track": "Трек",
    "search_kind_album": "Альбом",
    "search_kind_playlist": "Плейлист",
    "search_kind_artist": "Исполнитель",

    # --- artist ---
    "artist_usage": "Использование:\n/artist имя исполнителя",
    "artist_not_found": "Исполнитель «{name}» не найден.",
    "artist_header": "🎤 {name}",
    "artist_top_header": "Лучшие треки:",
    "artist_albums_header": "Альбомы:",

    # --- quality ---
    "quality_hint_128": "Небольшой размер — если мало места",
    "quality_hint_192": "Сбалансированно — хорошее качество",
    "quality_hint_256": "По умолчанию в боте",
    "quality_hint_320": "Лучший MP3",
    "quality_hint_original": "Без конвертации — исходный файл как есть",
    "quality_status_kbps": "🎚 Текущее качество: {value} kbps",
    "quality_status_original": "🎚 Текущее качество: original (без конвертации)",
    "quality_status_footer": "Нажми одну из кнопок ниже.",
    "quality_set_kbps": "✅ Качество установлено на {value} kbps.",
    "quality_set_original": "✅ Качество установлено на original (без конвертации).",
    "quality_invalid": "Недопустимое качество. Варианты: 128 · 192 · 256 · 320 · original",

    # --- artist follow ---
    "follow_success": (
        "✅ Ты подписался на «{artist}» — сообщу, когда выйдет новый альбом!"
    ),
    "unfollow_success": "🔕 Подписка на «{artist}» отменена.",
    "already_following": "Ты уже подписан на «{artist}».",
    "not_following": "Ты ещё ни на кого не подписан — нажми «Подписаться»!",
    "following_header": "🎙 Исполнители, за которыми ты следишь:",
    "following_alerts_legend": "🔔 уведомления о релизах включены · 🔕 без звука (вы по-прежнему подписаны)",
    "artist_alerts_muted": "🔕 Уведомления о релизах {name} отключены. Вы по-прежнему подписаны; включить снова можно в /following.",
    "artist_alerts_unmuted": "🔔 Уведомления о релизах {name} снова включены.",
    "btn_mute_artist_alerts": "🔕 Отключить уведомления об артисте",
    "follow_usage": "Использование:\n/follow имя исполнителя",
    "btn_follow": "🔔 Подписаться на {artist}",
    "btn_unfollow": "🔕 Отписаться от {artist}",
    "new_release_notification": (
        "🔔 Новый релиз!\n"
        "\n"
        "🎤 {artist}\n"
        "💿 {album}{date_line}\n"
        "\n"
        "Нажми кнопку ниже, чтобы скачать альбом 👇"
    ),
    "new_release_date_line": "\n📅 {date}",

    # --- main menu ---
    "menu_follow": "🔔 Подписаться",
    "menu_support": "💬 Поддержка",
    "menu_search": "🔎 Поиск трека",
    "menu_artist": "🎙 Обзор исполнителя",
    "menu_quality": "🎛 Качество звука",
    "cmd_browse": "Жанры",
    "menu_browse": "🎼 Жанры",
    "browse_header": "🎼 Выберите жанр, чтобы увидеть его топ-треки прямо сейчас (чарты Deezer):",
    "browse_btn_genres": "⬅️ Жанры",
    "browse_empty": "Не удалось загрузить чарт {genre}. Попробуйте позже.",
    "browse_genre_header": "🎼 {genre} — топ-треки",
    "browse_btn_all": "⬇️ Скачать все {count}",
    "menu_help": "📚 Полное руководство",
    "menu_history": "🕐 История загрузок",
    "menu_liked": "💖 Избранное",
    "cmd_playlists": "Ваши плейлисты",
    "menu_playlists": "🎶 Плейлисты",
    "btn_add_playlist": "➕ Плейлист",
    "upl_empty": "У вас пока нет плейлистов. Создайте плейлист и добавляйте песни кнопкой ➕ Плейлист под любым треком.",
    "upl_header": "🎶 Ваши плейлисты ({count}/{max})",
    "upl_btn_new": "➕ Новый плейлист",
    "upl_view_header": "🎶 {name}\nТреков: {count} · {visibility}",
    "upl_public": "публичный",
    "upl_private": "личный",
    "upl_followers": "⭐ Подписчиков: {count}",
    "upl_no_tracks": "Треков пока нет. Добавляйте песни кнопкой ➕ Плейлист под любым треком.",
    "upl_page": "Страница {page}/{pages}",
    "upl_btn_download": "⬇️ Скачать все",
    "upl_btn_edit": "↕️ Изменить треки",
    "upl_btn_rename": "✏️ Переименовать",
    "upl_btn_make_private": "🔒 Сделать личным",
    "upl_btn_make_public": "🌐 Сделать публичным",
    "upl_btn_share": "🔗 Поделиться",
    "upl_btn_delete": "🗑 Удалить",
    "upl_btn_unfollow": "Отписаться",
    "upl_btn_follow": "⭐ Подписаться",
    "upl_btn_all": "⬅️ Все плейлисты",
    "upl_btn_remove": "✖️ Убрать",
    "upl_btn_done": "✅ Готово",
    "upl_edit_header": "↕️ Редактирование {name}: перемещайте треки ⬆️ ⬇️ или убирайте их.",
    "upl_pick": "В какой плейлист добавить трек?",
    "upl_not_found": "Плейлист не найден или он личный.",
    "upl_name_empty": "Название не может быть пустым. Отправьте название плейлиста.",
    "upl_limit_playlists": "Достигнут лимит в {max} плейлистов. Удалите один или оформите Premium.",
    "upl_track_expired": "Кнопка устарела. Откройте трек снова и повторите.",
    "upl_track_exists": "Уже есть в {name}.",
    "upl_limit_tracks": "Плейлист заполнен ({max} треков). Premium увеличивает лимит.",
    "upl_track_added": "✅ {title} добавлен в {name}.",
    "upl_renamed": "✅ Переименовано.",
    "upl_created": "✅ Создан плейлист {name}.",
    "upl_ask_name": "Отправьте название нового плейлиста.",
    "upl_ask_rename": "Отправьте новое название для {name}.",
    "upl_share": "🔗 {name} теперь публичный. Любой со ссылкой может открыть его и подписаться:\n{link}",
    "upl_btn_delete_yes": "🗑 Да, удалить",
    "upl_btn_delete_no": "Отмена",
    "upl_delete_confirm": "Удалить {name}? Это нельзя отменить.",
    "upl_deleted": "🗑 {name} удалён.",
    "menu_top": "🔥 Самое популярное",
    "menu_discover": "🎯 Для тебя",
    "menu_following": "🔔 Мои исполнители",
    "menu_invite": "🎁 Пригласить друга",
    "menu_premium": "💠 Премиум",
    "menu_aboutme": "🤖 О боте",
    "menu_cancel": "⛔ Отменить текущую задачу",
    "btn_stop": "⏹ Стоп",
    "btn_stop_ack": "Останавливаем…",
    "menu_back": "🔙 Назад в меню",
    "menu_lang": "🌐 Язык",
    "menu_admin": "🛠 Админ",
    "menu_admin_back": "🔙 Админ-панель",
    "admin_menu_text": "🛠 Админ-панель — выбери инструмент:",
    "admin_stats": "📊 Статистика",
    "admin_report": "📈 Дашборд",
    "admin_reports": "📋 Жалобы пользователей",
    "admin_users": "👥 Пользователи",
    "admin_creds": "🔑 Доступы",
    "admin_cookies": "🍪 Cookies",
    "admin_export": "📤 Экспорт",
    "admin_viplog": "🧪 VIP-лог",
    "admin_broadcast": "📣 Рассылка",
    "admin_changelog": "✨ Changelog",
    "admin_channelid": "🆔 ID канала",
    "admin_grant": "➕ Выдать",
    "admin_topup": "💰 Пополнить",
    "admin_user_music": "🎵 Музыка пользователей",
    "menu_submit_music": "📤 Отправить трек",
    "menu_my_submissions": "📋 Мои загрузки",
    "admin_broadcast_usage": "Использование: /broadcast <сообщение>",
    "admin_grant_usage": "Использование: /grant <user_id> <premium|unlimited> <days>",
    "admin_topup_usage": "Использование: /topup <user_id> [amount]",
    "admin_channelid_usage": (
        "Перешли сюда пост из VIP-канала (с именем отправителя)\n"
        "или отправь /channelid в самом канале."
    ),
    "awiz_cancel": "❌ Отмена",
    "awiz_confirm": "✅ Подтвердить",
    "awiz_cancelled": "Отменено.",
    "awiz_invalid_user": "Это не похоже на ID. Пришли число, @username или выбери из списка.",
    "awiz_pick_user": "Кому применить?\nПришли ID или @username либо выбери недавнего пользователя.",
    "awiz_grant_tier": "Выдать {user} — какой план?",
    "awiz_tier_premium": "⭐ Премиум",
    "awiz_tier_unlimited": "♾ Безлимит",
    "awiz_grant_days": "{user} → {tier}\nНа сколько дней?",
    "awiz_days_7": "7 дней",
    "awiz_days_30": "30 дней",
    "awiz_days_90": "90 дней",
    "awiz_days_custom": "Своё…",
    "awiz_grant_days_custom": "Пришли число дней (например 14).",
    "awiz_grant_confirm": "Выдать {tier} пользователю {user} на {days} дн.?",
    "awiz_topup_amount": "Пополнение для {user} — сколько дополнительных загрузок?",
    "awiz_amt_default": "По умолчанию ({amount})",
    "awiz_amt_custom": "Своё…",
    "awiz_topup_amount_custom": "Пришли число дополнительных загрузок.",
    "awiz_topup_confirm": "Добавить +{amount} загрузок сегодня для {user}?",
    "awiz_broadcast_ask": "Пришли текст рассылки следующим сообщением.",
    "awiz_broadcast_empty": "Пустое сообщение — пришли текст рассылки.",
    "awiz_broadcast_confirm": "Отправить это {count} пользователям?\n\n{preview}",
    "awiz_broadcast_done": "Рассылка завершена: отправлено={sent}, ошибок={failed}",
    "awiz_viplog_ask": "Статус VIP-лога:\n\n{status}\n\nОтправить тестовое сообщение в VIP-канал?",
    "awiz_viplog_send": "🧪 Отправить тест",
    "awiz_reports_ask": "Жалобы — открыть список или прислать ID.",
    "awiz_reports_list": "📋 Список",
    "awiz_reports_id": "🔎 Ввести ID",
    "awiz_reports_ask_id": "Пришли ID жалобы (число).",
    "awiz_reports_bad_id": "Неверный ID. Пришли число или вернись назад.",
    "awiz_user_ask": "Пришли ID или @username либо выбери недавнего пользователя.",
    "awiz_channelid_ask": (
        "Перешли сюда пост из VIP-канала (с именем отправителя).\n"
        "Или отправь /channelid в самом канале."
    ),
    "awiz_channelid_need_forward": "Нужен пересланный пост канала. Перешли или отмени.",
    "awiz_export_ask": "Экспортировать всю базу в JSON?",
    "awiz_export_go": "📤 Экспортировать",

    # --- changelog broadcast ---
    "changelog_header": "✨ Что нового в HiiT Radio",
    "changelog_admin_prompt": (
        "После перезапуска найдены заметки для changelog.\n"
        "При необходимости отредактируй, затем Отправь — для каждого языка будет карточка "
        "для проверки, правки, перегенерации или отдельной отправки. Или Пропусти, чтобы архивировать без рассылки."
    ),
    "changelog_admin_preview": "Превью заметок:\n{preview}",
    "changelog_btn_send": "✅ Отправить changelog",
    "changelog_btn_edit": "✏️ Изменить заметки",
    "changelog_btn_skip": "⏭ Пропустить",
    "changelog_btn_regenerate": "🔄 Перегенерировать",
    "changelog_review_started": "Проверь каждый язык ниже. Отправь, пропусти, измени или перегенерируй по языку.",
    "changelog_lang_card": "{lang_name} ({count} пользователей)\n\n{header}\n\n{body}",
    "changelog_lang_sent": "✅ Отправлено: {sent} ок, {failed} ошибок.",
    "changelog_lang_skipped": "⏭ Пропущено для {lang_name}.",
    "changelog_lang_regenerating": "⏳ Перегенерация {lang_name}…",
    "changelog_lang_edit_prompt": "Отправь текст changelog на {lang_name} следующим сообщением.",
    "changelog_lang_edit_saved": "✅ Текст {lang_name} обновлён.",
    "changelog_lang_edit_empty": "Пустое сообщение — отправь текст changelog на {lang_name}.",
    "changelog_lang_llm_failed": "Не удалось сгенерировать текст для {lang_name}. Перегенерируй или отредактируй вручную.",
    "changelog_all_done": (
        "Все языки обработаны. Отправлено: {sent_langs}, пропущено: {skipped_langs}. "
        "Сообщения пользователям: {sent} ок, {failed} ошибок."
    ),
    "changelog_edit_prompt": (
        "Отправь обновлённые заметки changelog следующим сообщением.\n"
        "Английский подойдёт — LLM локализует для каждого пользователя.\n"
        "Твоё сообщение полностью заменит ожидающие заметки."
    ),
    "changelog_edit_saved": "✅ Заметки обновлены. Отправь, измени снова или пропусти.",
    "changelog_edit_empty": "Пустое сообщение — отправь текст заметок, чтобы заменить changelog.",
    "changelog_edit_failed": "Не удалось сохранить заметки. Попробуй ещё раз.",
    "changelog_generating": "⏳ Готовлю локализованные changelog…",
    "changelog_done": "Рассылка changelog завершена: отправлено={sent}, ошибок={failed}",
    "changelog_skipped": "Changelog пропущен. Заметки архивированы.",
    "changelog_empty": "Нет ожидающих заметок changelog.",
    "changelog_llm_unavailable": (
        "Есть заметки changelog, но LLM не настроен.\n"
        "Задай LLM_API_KEY / LLM_API_BASE и перезапусти — или пропусти, чтобы архивировать."
    ),
    "changelog_llm_failed": (
        "Не удалось сгенерировать changelog через LLM. Заметки остались на месте."
    ),
    "changelog_busy": "Рассылка changelog уже идёт.",
    "changelog_forbidden": "Только для админа.",
    "changelog_btn_manual_new": "✍️ Новый changelog",
    "changelog_btn_skipped_list": "⏭ Пропущенные changelog ({count})",
    "changelog_skipped_header": "Пропущенные changelog ({count}) — стр. {page}/{pages}",
    "changelog_skipped_empty": "Пропущенных changelog нет.",
    "changelog_skipped_line": "#{id} · {date} · {langs} · {preview}",
    "changelog_skipped_detail": "Пропущенный changelog #{id}\nДата: {date}\nСтатус: {status}\nЯзыки: {langs}\n\n{notes}",
    "changelog_btn_summarize_all": "🧠 Сводка всех ({count})",
    "changelog_summarizing": "⏳ Объединяю {count} changelog с помощью LLM…",
    "changelog_summary_ready": "🧠 Общая сводка {count} changelog:\n\n{notes}\n\nНажмите «Проверить и отправить», чтобы локализовать по языкам. Как только отправлен хотя бы один язык, объединённые changelog отмечаются как отправленные.",
    "changelog_btn_summary_send": "📣 Проверить и отправить",
    "changelog_summary_failed": "Не удалось объединить changelog с помощью LLM. Ничего не изменено.",
    "changelog_summary_expired": "Срок действия сводки истёк. Откройте список пропущенных и создайте сводку снова.",
    "changelog_btn_skipped_send": "📣 Разослать",
    "changelog_btn_skipped_delete": "🗑 Удалить",
    "changelog_btn_skipped_back": "⬅️ Назад",
    "changelog_skipped_deleted": "Пропущенный changelog удалён.",
    "changelog_skipped_not_found": "Пропущенный changelog не найден.",
    "changelog_skipped_langs_all": "все языки",
    "changelog_skipped_status_skipped": "пропущен",
    "changelog_skipped_status_partial": "отправлен частично",
    "changelog_skipped_reminder": "📌 Пропущенных changelog: {count}. Открой Админ → Changelog, чтобы разослать их.",
    "changelog_manual_intro": (
        "Нет заметок в CHANGELOG_PENDING.md.\n"
        "Нажми Новый changelog или добавь заметки в файл repo и перезапусти бота."
    ),
    "changelog_manual_prompt": (
        "Отправь заметки changelog следующим сообщением.\n"
        "Английский подойдёт — LLM локализует для каждого языка.\n"
        "Перед отправкой проверишь карточку для каждого языка."
    ),
    "changelog_manual_empty": "Пустое сообщение — отправь текст changelog.",
    "changelog_pending_admin_header": "Changelog в очереди (CHANGELOG_PENDING.md):",

    # --- user music submissions ---
    "usub_prompt_audio": "Отправь аудиофайл или MP3-документ со своим треком.",
    "usub_prompt_title": "Название трека?",
    "usub_prompt_artist": "Имя исполнителя?",
    "usub_prompt_genre": "Выбери жанр:",
    "usub_prompt_genre_other": "Напиши жанр:",
    "usub_prompt_artwork": "Отправь обложку (фото или файл-изображение).",
    "usub_submitted": "✅ Отправлено на проверку: {title} — {artist}",
    "usub_quota_max_pending": "У тебя уже 3 трека ждут проверки. Отзови один или дождись админа.",
    "usub_quota_daily": "Можно отправлять до 3 треков в день. Попробуй завтра.",
    "usub_bad_audio": "Не удалось использовать этот файл. Отправь MP3 или другой аудиоформат.",
    "usub_audio_too_large": "Файл слишком большой (макс. {max_mb} МБ).",
    "usub_bad_artwork": "Отправь фото или изображение для обложки.",
    "usub_title_invalid": "Название должно быть от 1 до 200 символов.",
    "usub_artist_invalid": "Имя исполнителя должно быть от 1 до 200 символов.",
    "usub_genre_invalid": "Жанр должен быть от 1 до 80 символов.",
    "usub_session_expired": "Сессия загрузки истекла — начни заново из меню.",
    "usub_meta_confirm": "Добавить этот трек в библиотеку?\n🎵 {title}\n👤 {artist}",
    "usub_btn_meta_ok": "✅ Всё верно",
    "usub_btn_meta_edit": "✏️ Изменить данные",
    "usub_btn_use_file_cover": "🖼 Взять обложку из файла",
    "usub_not_found": "Заявка не найдена.",
    "usub_withdrawn": "Отозвано — проверяться не будет.",
    "usub_no_artwork": "Обложка не сохранена.",
    "usub_my_header": "📋 Твои отправленные треки",
    "usub_my_empty": "Пока ничего нет.",
    "usub_my_line": "• {title} — {artist} ({status})",
    "usub_detail": "🎵 {title}\n👤 {artist}\n🎼 {genre}\n📌 {status}",
    "usub_btn_submit": "📤 Отправить ещё",
    "usub_btn_my_list": "📋 Мои загрузки",
    "usub_btn_withdraw": "🗑 Отозвать",
    "usub_status_pending": "На проверке",
    "usub_status_approved": "Одобрено",
    "usub_status_rejected": "Отклонено",
    "usub_status_withdrawn": "Отозвано",
    "usub_genre_pop": "Поп",
    "usub_genre_rock": "Рок",
    "usub_genre_hiphop": "Хип-хоп",
    "usub_genre_electronic": "Электронная",
    "usub_genre_classical": "Классика",
    "usub_genre_jazz": "Джаз",
    "usub_genre_folk": "Фолк",
    "usub_genre_metal": "Метал",
    "usub_genre_rnb": "R&B",
    "usub_genre_other": "Другое",
    "usub_admin_new": "🎵 Новая заявка сообщества #{id}\n{title} — {artist}\nОт {user_id} {username}",
    "usub_admin_review": "Проверить",
    "usub_admin_queue_header": "Музыка пользователей на проверке ({count})",
    "usub_admin_queue_empty": "Очередь пуста.",
    "usub_admin_queue_line": "#{id} {title} — {artist} ({user})",
    "usub_admin_detail": "Заявка #{id}\n{title} — {artist}\nЖанр: {genre}\nСтатус: {status}\nПользователь: {user_id} ({username})",
    "usub_admin_listen": "▶️ Слушать",
    "usub_admin_artwork": "🖼 Обложка",
    "usub_admin_approve": "✅ Одобрить",
    "usub_admin_reject": "❌ Отклонить",
    "usub_admin_back_queue": "📋 Очередь",
    "usub_admin_approved_ok": "Одобрено #{id} — теперь доступно в поиске.",
    "usub_admin_reject_prompt": "Выбери причину или отправь короткое сообщение:",
    "usub_admin_rejected_ok": "Отклонено #{id}.",
    "usub_reject_low_quality": "Низкое качество",
    "usub_reject_rights": "Права / копирайт",
    "usub_reject_metadata": "Неверные метаданные",
    "usub_approved_user": "✅ Твой трек «{title}» одобрен — все могут найти и скачать его.",
    "usub_approved_user_bonus": "✅ Твой трек «{title}» одобрен.\n+{bonus} дополнительных загрузок на сегодня ({used}/{limit}).",
    "usub_rejected_user": "Твоя заявка «{title}» не одобрена.\nПричина: {reason}",

    # --- language selection ---
    "lang_choose": "🌐 Выбери язык бота:",
    "lang_set": "✅ Язык установлен: {lang_name}.",
    "lang_name_fa": "فارسی",
    "lang_name_en": "English",
    "lang_name_fr": "Français",
    "lang_name_es": "Español",
    "lang_name_ru": "Русский",
    "lang_name_it": "Italiano",
    # --- admin ops (en fallback) ---
    'cmd_mix': 'Личный микс недели',
    'cmd_gift': 'Подарить Premium другу',
    'cmd_terms': 'Условия и возвраты',
    'cmd_paysupport': 'Помощь с оплатой',
    'cmd_payments': 'Список платежей Stars',
    'cmd_refund': 'Вернуть платёж Stars',
    'menu_mix': '🎧 Микс недели',
    'menu_gift': '🎁 Подарить Premium',
    'help_new_features': 'Новое:\n• Отправь голосовое или видео, и я назову песню\n• /mix — личный микс каждую неделю\n• /gift — подари Premium другу\n• «Не та версия?» под каждым треком покажет другие версии',
    'btn_wrong_version': '🔀 Не та версия?',
    'alt_searching': 'Ищу другие версии…',
    'alt_header': 'Другие версии «{title}». Выбери одну. Первая замена бесплатна.',
    'alt_none': 'Другой версии этого трека не нашлось.',
    'recog_working': '🎧 Слушаю…',
    'recog_found': '🎵 Похоже, это:\n{title} — {artist}',
    'recog_not_found': 'Не удалось распознать песню в этом фрагменте. Попробуй 10–20 секунд с меньшим фоновым шумом.',
    'recog_too_large': 'Файл слишком большой. Отправь фрагмент меньше 20 МБ.',
    'recog_rate_limited': 'За этот час ты распознал много песен. Попробуй чуть позже.',
    'recog_unavailable': 'Распознавание песен сейчас недоступно. Попробуй позже.',
    'btn_recog_download': '⬇️ Скачать',
    'mix_status_on': '🎧 Микс недели включён. Каждую неделю я буду присылать личные подборки и новинки артистов, на которых ты подписан.',
    'mix_status_off': '🎧 Включи микс недели, чтобы раз в неделю получать личные подборки и новинки артистов, на которых ты подписан.',
    'btn_mix_on': 'Включить микс недели',
    'btn_mix_off': 'Выключить микс недели',
    'mix_enabled': '✅ Микс недели включён. Первый уже в пути.',
    'mix_disabled': 'Микс недели выключен.',
    'mix_header': '🎧 Твой микс недели',
    'mix_new_releases': '🆕 Новинки артистов, на которых ты подписан:',
    'btn_mix_daily': '📅 Подборка на день',
    'btn_mix_weekly': '🗓 Недельный микс',
    'mix_status_daily': '🎧 Ежедневная подборка включена. Каждый день я буду присылать 5 песен на основе твоих недавних загрузок.',
    'mix_set_daily': '✅ Ежедневная подборка включена: 5 новых песен каждый день по твоим недавним загрузкам.',
    'mix_set_weekly': '✅ Недельный микс включён: личные подборки и новинки раз в неделю.',
    'mix_header_daily': '🎧 5 песен для тебя на сегодня',
    'mix_feedback_like': '👍 Понял, буду присылать похожее.',
    'mix_feedback_dislike': '👎 Понял, такие песни буду пропускать.',
    'gift_intro': '🎁 Купи Premium для друга. Ты получишь ссылку, которую нужно ему отправить, и подарок активируется, когда он её откроет. Пользоваться ботом раньше не обязательно.',
    'btn_gift_menu': '🎁 Подарить Premium другу',
    'btn_gift_weekly': '🎁 Подарок на 7 дней — {stars}⭐',
    'btn_gift_monthly': '🎁 Подарок на 30 дней — {stars}⭐',
    'gift_bought': '🎁 Твой подарок на {days} дн. готов. Отправь эту ссылку другу. Она работает один раз:\n{link}',
    'btn_gift_share': '📤 Отправить другу',
    'gift_share_text': 'Подарок Premium для тебя в HiiT Radio 🎁',
    'gift_invalid': 'Эта подарочная ссылка недействительна или за неё сделан возврат.',
    'gift_already_used': 'Этот подарок уже активирован.',
    'gift_redeemed_buyer': '🎁 Твой подарок только что активировали.',
    'gift_revoked_recipient': 'Покупатель вернул деньги за активированный тобой подарок Premium, поэтому он отключён.',
    'payment_delayed': 'Оплата прошла, но выдача задерживается. Она произойдёт автоматически в течение часа. Если нет, используй /paysupport.',
    'payment_refunded_user': '↩️ Оплата возвращена, покупка отключена.',
    'premium_policy_note': 'Дневной пропуск заканчивается в полночь по Тегерану. Условия: /terms · Помощь с оплатой: /paysupport',
    'terms_text': 'Условия покупки\n\n• Покупки цифровые и оплачиваются Telegram Stars.\n• Дневной пропуск добавляет загрузки только на текущий день. Неиспользованные сгорают в полночь по Тегерану.\n• Premium действует указанное число дней. Подарочная ссылка работает один раз и активируется при открытии.\n• Возврат: отправь запрос через /paysupport. Администратор рассматривает каждый запрос. Возврат отменяет покупку, включая уже активированный подарок.\n• Голосовые и видео для распознавания песен передаются стороннему сервису распознавания, и этот бот их не хранит.\n• Сервис зависит от третьих сторон и может измениться или прерваться.',
    'paysupport_intro': 'Напиши в следующем сообщении, что случилось с оплатой.\n\nТвои недавние платежи:\n{payments}',
    'paysupport_none': 'Записей нет.',
    'prompt_paysupport': 'Напиши, что случилось с оплатой.',
    'paysupport_sent': '✅ Отправлено администратору. Ответ придёт сюда.',
    'vip_evt_payments_reconciled': 'Stars payments reconciled',
    'vip_fld_applied': 'Payments applied',
    'vip_fld_refunded': 'Refunds applied',
    "creds_header": 'Credentials status:',
    "creds_yt_section": '▶ YouTube (audio downloads — all links)',
    "creds_yt_anon": "  ✓ Downloads run without cookies",
    "creds_yt_fallback_file": "  • Fallback if YouTube refuses: {path}",
    "creds_yt_fallback_browser": "  • Fallback if YouTube refuses: browser {browser}",
    "creds_yt_blocked_hint": "    → YouTube may be blocking this IP — see SETUP_CREDENTIALS.md",
    "creds_result_fail": "Result: YouTube is not ready — see the probe detail above.",
    "creds_yt_live_ok": '  ✓ Live probe: {detail}',
    "creds_yt_live_fail": '  ✗ Live probe: {detail}',
    "creds_spotify_section": '▶ Spotify API (metadata only — audio from YouTube)',
    "creds_spotify_ok": '  ✓ SPOTIFY_CLIENT_ID / SECRET set in .env',
    "creds_spotify_embed_note": '  (On 403 errors, embed is used for track/album/playlist links)',
    "creds_spotify_missing": '  ✗ Missing CLIENT_ID/SECRET — Spotify links use embed',
    "creds_result_ok": 'Result: YouTube is ready for downloads.',
    "admin_stats_users": 'Users: {count}',
    "admin_stats_downloads": 'Downloads: {count}',
    "admin_stats_cache_rate": 'Cache hit rate: {pct} ({cached}/{total})',
    "admin_stats_top_artists": 'Top artists:',
    "admin_stats_top_songs": 'Top tracks:',
    "admin_stats_platforms": 'Platforms:',
    "admin_stats_skipped_changelog": 'Skipped changelogs (DB): {count}',
    "admin_stats_error_reports": 'Submitted user reports: {count}',
    "admin_stats_footer": 'Full dashboard: /report  ·  User reports: /reports',
    "admin_channelid_in_channel": ('Chat id: `{chat_id}`\n\nIn .env:\nVIP_LOG_CHANNEL_ID={chat_id}'),
    "admin_channelid_chat_id": 'Chat id: `{chat_id}`',
    "admin_channelid_type": 'Type: {chat_type}',
    "admin_channelid_title": 'Title: {title}',
    "admin_channelid_username": 'Username: @{username}',
    "admin_channelid_env_hint": ('\nAdd to .env:\nVIP_LOG_CHANNEL_ID={chat_id}'),
    "admin_vip_startup_broken": ('⚠️ VIP logging is not working.\nMake the bot a private channel admin, set VIP_LOG_CHANNEL_ID in .env, then run /viplogtest.'),
    "admin_vip_env_missing": 'VIP_LOG_CHANNEL_ID is not set in .env',
    "admin_vip_not_admin": 'Bot is not a channel administrator',
    "admin_vip_no_post": 'Bot cannot post messages in the channel',
    "admin_vip_not_member": 'Bot is not a chat member (status: {status})',
    "admin_vip_test_title": 'VIP log test',
    "admin_vip_test_channel": 'Channel: {title}',
    "admin_vip_test_id": 'Id: {chat_id}',
    "admin_vip_send_failed": 'Could not send message — check server logs',
    "admin_vip_test_ok": 'Test message sent to {title} (id={chat_id})',
    "admin_vip_forbidden_hint": '{error}. Make the bot a channel admin with post permission. Chat id must be numeric (e.g. -1001234567890).',
    "admin_vip_status_disabled": ('VIP logging is disabled.\n\n1. Add the bot as admin of a private channel (with post permission)\n2. In the channel run /channelid@HiiTRadioBot or forward a post\n3. In .env set:\nVIP_LOG_CHANNEL_ID=-100xxxxxxxxxx\n4. Restart the bot\n\nTest: /viplogtest'),
    "admin_vip_status_enabled": ('VIP_LOG_CHANNEL_ID={channel}\nParsed id: {parsed}\n\nSend a test: /viplogtest'),
    "vip_log_user_fmt": 'id={user_id}',
    "vip_evt_startup": 'Bot startup',
    "vip_evt_shutdown": 'Bot shutdown',
    "vip_evt_gate_denied": 'Blocked — not a channel member',
    "vip_evt_rate_limit": 'Rate limit',
    "vip_evt_dl_start": 'Download started',
    "vip_evt_cache_hit": 'Cache hit',
    "vip_evt_request": 'Request',
    "vip_evt_dl_ok": 'Download OK',
    "vip_evt_dl_fail": 'Download failed',
    "vip_evt_error": 'Error',
    "vip_evt_user_report": 'User error report',
    "vip_evt_pl_start": 'Playlist started',
    "vip_evt_pl_track": 'Playlist — track',
    "vip_evt_pl_done": 'Playlist finished',
    "vip_evt_broadcast": 'Broadcast',
    "vip_evt_cookie_health": 'YouTube cookie health',
    "vip_evt_button": 'Button',
    "vip_evt_inline": 'Inline',
    "vip_evt_command": 'Command',
    "vip_evt_message": 'Message',
    "vip_evt_channel_post": 'Channel post',
    "vip_evt_update": 'Update',
    "vip_fld_user": 'User',
    "vip_fld_chat": 'Chat',
    "vip_fld_data": 'Data',
    "vip_fld_search": 'Query',
    "vip_fld_text": 'Text',
    "vip_fld_kind": 'Kind',
    "vip_fld_gate": 'Gate',
    "vip_fld_vip_log": 'VIP log',
    "vip_fld_youtube": 'YouTube',
    "vip_fld_wait": 'Wait',
    "vip_fld_song": 'Track',
    "vip_fld_artist": 'Artist',
    "vip_fld_source": 'Source',
    "vip_fld_platform": 'Platform',
    "vip_fld_cached": 'Cached',
    "vip_fld_playlist": 'Playlist',
    "vip_fld_reason": 'Reason',
    "vip_fld_message": 'Message',
    "vip_fld_detail": 'Detail',
    "vip_fld_error_kind": 'Kind',
    "vip_fld_error_code": 'Code',
    "vip_fld_collection": 'Collection',
    "vip_fld_count": 'Count',
    "vip_fld_progress": 'Progress',
    "vip_fld_status": 'Status',
    "vip_fld_sent": 'Sent',
    "vip_fld_failed": 'Failed',
    "vip_fld_stop_reason": 'Stop reason',
    "vip_fld_health": 'Status',
    "vip_fld_channel": 'Channel',
    "vip_val_yes": 'yes',
    "vip_val_no": 'no',
    "vip_val_healthy": 'OK',
    "vip_val_unhealthy": 'FAIL',
    "vip_cookie_alert_detail": 'YouTube cookies look invalid or expired. Re-export cookies.txt with a logged-in session (non-empty SID / __Secure-*PSID).',
    "vip_fld_removed": 'Removed',
    "vip_evt_job_cancel": "User job cancelled",
    "vip_evt_cache_sweep": "Cache sweep",
    "vip_evt_cache_sweep_fallback": "Cache sweep (fallback)",
    "vip_evt_cache_sweep_startup": "Cache sweep (startup)",
    "vip_evt_progress": "Progress",
    "vip_fld_label": "Label",
}
