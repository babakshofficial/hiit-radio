"""Italian (it) locale strings for the HiiT Radio bot."""

STRINGS = {
    # --- generic ---
    "unknown": "Sconosciuto",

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
    "btn_redownload": "🔄 Scarica di nuovo: {label}",
    "btn_download_indexed": "{index}. Scarica «{label}»",
    "btn_download": "Scarica «{label}»",

    # --- start / help / about ---
    "start_friend_name": "amico",
    "start_text": (
        "Ciao {name}! 🎶\n\n"
        "Benvenuto su HiiT Radio — il bot per scaricare musica senza limiti!\n\n"
        "Basta inviare il link di un brano, di un album o di una playlist "
        "(Spotify · Apple Music · Deezer · Shazam · YouTube · SoundCloud) "
        "oppure scrivere il nome di una canzone — al resto penso io.\n\n"
        "Inizia con i pulsanti qui sotto 👇"
    ),
    "cmd_start": "Apri menu principale",
    "cmd_search": "Cerca un brano",
    "cmd_artist": "Sfoglia artista",
    "cmd_follow": "Segui artista",
    "cmd_following": "Artisti seguiti",
    "cmd_history": "Cronologia download",
    "cmd_liked": "Preferiti",
    "cmd_top": "Più popolari",
    "cmd_discover": "Consigli per te",
    "cmd_quality": "Qualità audio",
    "cmd_premium": "Stato Premium",
    "cmd_invite": "Invita un amico",
    "cmd_submit": "Invia il tuo brano",
    "cmd_uploads": "I tuoi invii",
    "cmd_support": "Supporto",
    "cmd_lang": "Cambia lingua",
    "cmd_help": "Guida al bot",
    "cmd_aboutme": "Info su HiiT Radio",
    "cmd_stop": "Annulla download",
    "cmd_admin": "Pannello admin",
    "cmd_stats": "Statistiche",
    "cmd_report": "Dashboard",
    "cmd_reports": "Segnalazioni utenti",
    "cmd_users": "Elenco utenti",
    "cmd_user": "Dettaglio utente",
    "cmd_export": "Esporta database",
    "cmd_cookies": "Stato cookie YouTube",
    "cmd_creds": "Stato credenziali",
    "cmd_broadcast": "Messaggio a tutti",
    "cmd_grant": "Concedi Premium",
    "cmd_topup": "Ricarica quota",
    "cmd_supportend": "Chiudi sessione supporto",

    "help_text": (
        "Come si usa?\n\n"
        "1. Invia il link di un brano, di un album o di una playlist\n"
        "   (Spotify · Apple Music · Deezer · Shazam · YouTube · SoundCloud)\n"
        "2. Oppure scrivi il nome del brano e dell'artista\n"
        "3. Usa i pulsanti qui sotto per cerca, artisti, qualità e altro\n"
        "4. Oppure inline: {bot_inline} nome del brano — in qualsiasi chat\n\n"
        "Limite giornaliero gratuito: 10 download "
        "(premium: {premium_daily_limit}).\n"
        "Invia /stop in qualsiasi momento per fermare un download."
    ),
    "aboutme_text": (
        "🎙 Info su HiiT Radio\n"
        "\n"
        "Questo bot l'ho creato io, {developer_name}, per farti scaricare musica "
        "più facilmente.\n"
        "\n"
        "📻 Canale: {channel}{developer_line}\n"
        "\n"
        "Cosa sa fare?\n"
        "• Link Spotify / Apple / Deezer / Shazam / YouTube / SoundCloud\n"
        "• Ricerca e artisti dai pulsanti del menu\n"
        "• Qualità audio dal menu\n"
        "• Consigli personalizzati da Scopri\n"
        "\n"
        "Se hai un'idea o trovi un bug, scrivimi — mi fa piacere 😊"
    ),
    "aboutme_developer_line": "\n💬 Sviluppatore: {username}",

    # --- history ---
    "history_empty": (
        "Non hai ancora scaricato nulla — invia un brano e comparirà qui 🎧"
    ),
    "history_header": "📜 I tuoi download recenti:\n",

    # --- discover ---
    "discover_empty_history": (
        "Per i consigli personalizzati scarica prima qualche brano — "
        "poi premi /discover 🎧"
    ),
    "discover_not_configured": (
        "I consigli intelligenti non sono attivi al momento.\nRiprova a breve."
    ),
    "discover_preparing": "⏳ Sto preparando dei consigli per te...",
    "discover_llm_phase": "Sto ragionando sui tuoi gusti...",
    "discover_resolve_phase": "Sto cercando i brani ({done}/{total})...",
    "discover_llm_error": (
        "Adesso non riesco a darti consigli — riprova tra un po' 🙏"
    ),
    "discover_no_results": "Per ora non ho nuovi consigli — riprova più tardi.",
    "discover_header": "🎧 Scelti per te:\n",

    # --- cancel / jobs ---
    "cancel_ok": "⏹ Richiesta di stop registrata — l'operazione in corso si fermerà presto.",
    "cancel_ok_many": (
        "⏹ Richiesta di stop registrata per {count} operazioni — si fermeranno presto."
    ),
    "cancel_no_job": "In questo momento non hai operazioni attive.",
    "too_many_jobs": (
        "Non puoi eseguire più di {limit} operazioni contemporaneamente.\n"
        "Aspetta che finiscano oppure fermale con /stop."
    ),
    "download_cancelled": "Fermato.",
    "work_cancelled": "Operazione annullata.",

    # --- preview ---
    "preview_caption": "🎧 Anteprima di 30 secondi",
    "preview_caption_title": "🎧 Anteprima di 30 secondi\n{title}",
    "preview_caption_full": "🎧 Anteprima di 30 secondi\n{title} — {artist}",

    # --- quota / tiers ---
    "rate_limit": (
        "Per ora hai raggiunto il limite di download — torna tra {minutes} minuti 🙏"
    ),
    "tier_free": "Gratuito",
    "tier_premium": "Premium",
    "tier_unlimited": "Illimitato",
    "quota_exceeded": (
        "Hai raggiunto il limite di download di oggi ({used}/{limit}) — piano: {tier}.\n"
        "Puoi alzare il limite di oggi con le Stelle di Telegram, "
        "passare a premium o invitare 3 amici."
    ),

    # --- premium status ---
    "premium_status_title": "⭐ Stato dell'abbonamento",
    "premium_plan": "Piano: {tier}",
    "premium_expires": "Scadenza: {expires}",
    "premium_limit_unlimited": "Limite di oggi: illimitato",
    "premium_limit_today": "Download di oggi: {used}/{limit}",
    "premium_day": "Data: {day}",
    "premium_footer": (
        "Pass giornaliero: +{topup} download | "
        "Premium settimanale/mensile: {premium_daily} al giorno"
    ),

    # --- invite / referral ---
    "invite_status": (
        "🎁 Invita un amico\n"
        "Avanzamento: {toward}/{needed} (totale confermato: {credited})\n"
        "In attesa di iscrizione al canale: {pending}\n\n"
        "Per ogni 3 nuovi amici che entrano dal tuo link e si iscrivono al canale, "
        "ricevi +{topup} download per oggi.\n\n"
        "Link di invito:\n{link}"
    ),
    "referral_topup_granted": (
        "🎉 Hai completato tre inviti — +{amount} download aggiunti al tuo "
        "account per oggi.\n"
        "Guarda il prossimo traguardo con /invite."
    ),

    # --- payments ---
    "payment_failed": "Il pagamento non è andato a buon fine — riprova da /premium.",
    "payment_already_processed": "Questo pagamento è già stato applicato.",
    "payment_bonus_ok": "✅ +{amount} download attivati per oggi ({day}).",
    "payment_premium_ok": "✅ L'abbonamento {tier} è attivo fino al {expires}.",
    "btn_buy_daypass": "🔓 +{amount} download oggi — {stars}⭐",
    "btn_buy_weekly": "⭐ Premium 7 giorni — {stars}⭐",
    "btn_buy_monthly": "⭐ Premium 30 giorni — {stars}⭐",
    "btn_invite": "🎁 Invita un amico",

    # --- admin grants ---
    "grant_ok": "✅ Utente {user_id}: {tier} fino al {expires}",
    "topup_ok": "✅ Utente {user_id}: +{amount} per {day}",
    "grant_user_notice": (
        "🎁 Hai ricevuto {days} giorni di {tier}, attivo fino al {expires}.\n"
        "Invia un brano quando vuoi."
    ),
    "topup_user_notice": (
        "🎁 Sono stati aggiunti +{amount} download extra al tuo account per oggi ({day})."
    ),
    "grant_notify_failed": (
        "⚠️ Impossibile avvisare l'utente — forse deve prima avviare il bot."
    ),

    # --- download flow ---
    "searching": "⏳ Sto cercando il tuo brano...",
    "downloading": "⏳ Sto scaricando...",
    "metadata_not_found": (
        "Nessun risultato — invia di nuovo il link o il nome del brano 🙏"
    ),
    "not_music_query": (
        "Non sembra il nome di un brano — invia un link musicale "
        "oppure «artista - brano»"
    ),
    "collection_not_found": (
        "Non ho riconosciuto questo album o questa playlist — controlla il link e "
        "invialo di nuovo."
    ),
    "send_failed": "Non è stato possibile inviare il brano — riprova per favore 🙏",
    "download_not_found": (
        "Versione completa non trovata — forse cercando con un altro nome va meglio."
    ),
    "download_not_available": (
        "Questo brano non è ancora disponibile sulle nostre fonti. Se hai un link YouTube o SoundCloud, invialo direttamente."
    ),
    "download_fail_network": "Problema di connessione — riprova tra un minuto.",
    "download_fail_bot_check": (
        "Ora il download non è andato — riprova tra un po' o invia un altro nome."
    ),
    "download_fail_timeout": (
        "Il download è durato troppo e si è interrotto — riprova per favore 🙏"
    ),
    "download_fail_invalid": (
        "Il file non è stato scaricato correttamente — prova un altro link o nome."
    ),
    "record_not_found": "Questo elemento non è stato trovato nella cronologia.",
    "songs_not_found": "Nessun brano trovato — prova con un altro nome.",

    # --- similar ---
    "similar_preparing": "⏳ Sto cercando brani simili...",
    "similar_llm_phase": "Sto cercando brani simili...",
    "similar_resolve_phase": "Sto preparando la lista ({done}/{total})...",
    "similar_header": "🎧 Simili a «{title}»:\n",
    "similar_header_with_artist": "🎧 Simili a «{title} — {artist}»:\n",
    "similar_not_found": "Nessun brano simile trovato — riprova più tardi.",
    "nearby_header": "🎧 Vicino a «{title}» — scegline uno:\n",
    "nearby_header_with_artist": "🎧 Vicino a «{title} — {artist}» — scegline uno:\n",

    # --- favorites ---
    "liked_empty": "Non hai ancora aggiunto nulla ai preferiti ❤️",
    "liked_header": "❤️ I tuoi preferiti:\n",
    "favorite_added": "Aggiunto ai preferiti: {title}",
    "favorite_removed": "Rimosso dai preferiti: {title}",
    "favorite_missing": "Non ho trovato questo brano da aggiungere ai preferiti.",

    # --- top ---
    "top_header": "🏆 I più popolari ({period}):\n",
    "top_empty": "Per questo periodo non ci sono ancora statistiche.",
    "top_artists_header": "🎤 Artisti più popolari ({period}):\n",
    "chart_stats": "· picco #{peak} · {weeks} sett.",
    "chart_legend": "▲▼ variazione rispetto al periodo precedente · 🆕 nuova entrata",
    "chart_tab_songs": "🎵 Brani",
    "chart_tab_artists": "🎤 Artisti",
    "top_period_day": "24 ore",
    "top_period_week": "settimana",
    "top_period_all": "sempre",
    "cmd_new": "Novità",
    "menu_new_releases": "🆕 Novità",
    "new_releases_header": "🆕 Novità (ultimi {days} giorni) dagli artisti seguiti e dai più ascoltati della settimana:",
    "new_releases_loading": "⏳ Raccolgo le novità… riprova /new tra un minuto.",
    "new_releases_empty": "Nessuna novità negli ultimi {days} giorni da artisti seguiti o popolari. Segui artisti con /follow per vederli qui.",

    # --- lyrics / artwork ---
    "lyrics_not_found": "Testo di questo brano non trovato.",
    "lyrics_header": "📝 {title}\n\n",
    "lyrics_header_with_artist": "📝 {title} — {artist}\n\n",
    "artwork_not_found": "Copertina di questo brano non trovata.",
    "artwork_sending": "Sto preparando la copertina...",

    # --- picks / inline ---
    "pick_expired": "Questa selezione è scaduta — fai una nuova ricerca.",
    "pick_expired_short": "Questa selezione è scaduta — riprova.",
    "more_by_artist": "🎵 Altri brani di {artist}:\n",
    "inline_description": "{artist} — tocca per scaricare",

    # --- channel gate ---
    "gate_denied": (
        "Per usare il bot, iscriviti prima al canale @{channel} 🙏\n\n"
        "https://t.me/{channel}\n\n"
        "Dopo l'iscrizione, riprova."
    ),
    "gate_alert": "Iscriviti prima al canale.",

    # --- playlists ---
    "playlist_empty": "Nessun brano trovato in questa raccolta.",
    "playlist_default_name": "Playlist",
    "playlist_start": (
        "📋 Avvio del download: {name}\n"
        "Numero: {total} brani\n\n"
        "/stop per fermare l'operazione in corso"
    ),
    "playlist_capped": (
        "Questa playlist ha {original} brani. Invio solo i primi {limit}."
    ),
    "playlist_cancelled": "Fermato. Inviati: {sent}/{total}",
    "playlist_rate_limited": (
        "Limite di frequenza ({minutes} minuti). Inviati: {sent}/{total}"
    ),
    "playlist_summary": "Inviati: {sent}/{total}",
    "playlist_summary_failed": "Inviati: {sent}/{total} | Non riusciti: {failed}",
    "playlist_zip_sending": "📦 Sto creando lo ZIP ({count} brani) — {name}...",
    "playlist_zip_caption": "📦 {name} — {count} brani",

    # --- progress ---
    "progress_update": "📥 {label} {bar} {pct}%{counter}{detail_line}{eta_line}",
    "progress_counter": " — brano {current} di {total}",
    "progress_eta": "\n⏳ circa {m}:{s:02d}",
    "progress_done": "✅ {label} completato.",
    "progress_done_with_summary": "✅ {label} completato.\n{summary}",
    "progress_fail": "❌ {label} non riuscito.",
    "progress_fail_with_reason": "❌ {label} non riuscito.\n{reason}",
    "progress_label_track": "Brano",
    "progress_label_download": "Download",
    "progress_label_playlist": "Playlist",
    "progress_label_similar": "Simili",
    "progress_label_lyrics": "Testo",
    "progress_label_discover": "Scopri",
    "progress_searching": "Ricerca in corso...",
    "progress_searching_n": "Ricerca ({current}/{total})...",
    "progress_downloading": "Download in corso...",
    "progress_downloading_audio": "Download dell'audio...",
    "progress_preparing_link": "Preparazione del link...",
    "progress_starting_download": "Avvio del download...",
    "progress_tagging": "Tag e copertina...",
    "progress_sending": "Invio a Telegram...",
    "progress_ready": "Pronto",
    "progress_cache_fast": "Invio rapido dalla cache...",
    "progress_ready_send": "Pronto per l'invio a Telegram...",
    "progress_search_download": "Ricerca e download...",
    "progress_preparing": "Preparazione...",
    "progress_fetching_lyrics": "Recupero del testo...",

    # --- error reporting ---
    "error_report_button": "📩 Segnala all'assistenza",
    "error_retry_button": "🔄 Riprova",
    "error_retrying": "🔄 Nuovo tentativo...",
    "error_retry_unavailable": (
        "Per questo errore non si può riprovare — invia di nuovo il link o il nome."
    ),
    "error_report_sent": "\n\n✅ La tua segnalazione è stata registrata. Grazie!",
    "error_report_already_sent": "Questo errore è già stato segnalato.",
    "error_report_rate_limited": "Limite di segnalazioni — riprova domani.",

    # --- support chat ---
    "support_admin_prompt": (
        "Modalità risposta attiva — segnalazione #{report_id} (utente {user_id})\n"
        "Qualsiasi messaggio invii arriva direttamente all'utente.\n"
        "Fine della conversazione: /supportend"
    ),
    "support_user_message": (
        "📩 Messaggio dall'assistenza HiiT Radio\n\n"
        "{admin_text}\n\n"
        "Per rispondere: /support il tuo messaggio"
    ),
    "support_user_opened": (
        "L'assistenza ti ha contattato per la tua segnalazione di errore.\n"
        "Usa /support per rispondere — gli altri messaggi servono come sempre "
        "a scaricare musica."
    ),
    "support_user_closed": (
        "La conversazione con l'assistenza è terminata. "
        "Se hai ancora problemi, invia una nuova segnalazione."
    ),
    "support_no_thread": (
        "Non hai una conversazione attiva con l'assistenza.\n"
        "Usa prima il pulsante «📩 Segnala all'assistenza» su un messaggio di errore; "
        "dopo la risposta dell'assistenza potrai scrivere con /support."
    ),
    "support_usage": (
        "Uso: /support il tuo messaggio\n"
        "Funziona solo se l'assistenza ha risposto alla tua segnalazione."
    ),
    "support_admin_usage": (
        "Sei un amministratore.\n"
        "• Premi «Rispondi» su una segnalazione, poi ogni messaggio di testo "
        "va all'utente\n"
        "• Fine: /supportend"
    ),
    "support_empty_message": "Messaggio vuoto — scrivi il testo dopo /support.",
    "support_sent_admin": "✅ Messaggio inviato all'utente {user_id}.",
    "support_sent_user": "✅ Il tuo messaggio è arrivato all'assistenza.",
    "support_forward_to_admin": (
        "💬 Risposta dell'utente ({user_label}) — segnalazione #{report_id}\n\n{text}"
    ),
    "support_send_failed_blocked": "Invio non riuscito — l'utente ha bloccato il bot.",
    "support_send_failed": "Invio non riuscito — riprova più tardi.",
    "support_thread_ended_admin": "Conversazione #{thread_id} chiusa.",
    "support_thread_ended_no_open": "Non c'è nessuna conversazione aperta.",
    "support_reply_button": "💬 Rispondi all'utente",
    "support_end_button": "⏹ Termina la conversazione",
    "support_report_not_found": "Segnalazione non trovata o non ancora inviata.",

    # --- cookies (admin) ---
    "cookies_status_title": "🍪 Stato dei cookie YouTube",
    "cookies_state_ok": "integro",
    "cookies_state_bad": "non integro",
    "cookies_status_state": "Stato: {state}",
    "cookies_status_detail": "Dettagli: {detail}",
    "cookies_status_path": "Percorso: {path}",
    "cookies_status_updated": "Ultimo aggiornamento: {updated}",
    "cookies_status_footer": (
        "Per aggiornare, invia qui il file cookies.txt come documento "
        "(esportazione Netscape da un browser con l'accesso attivo su youtube.com)."
    ),
    "cookies_accepted": "✅ cookies.txt aggiornato.\nDettagli: {detail}",
    "cookies_accepted_backup": (
        "\nLa versione precedente è stata salvata in cookies.txt.bak."
    ),
    "cookies_rejected": (
        "❌ Questo file di cookie non è valido e non è stato salvato.\n"
        "Dettagli: {detail}\n\n"
        "Rifai l'esportazione Netscape mentre sei collegato a youtube.com."
    ),
    "cookies_too_large": "❌ Il file è troppo grande (oltre {limit_kb} KB).",

    # --- track action buttons ---
    "btn_more_by_artist": "Altri brani",
    "btn_similar": "Brani simili",
    "btn_lyrics": "Testo",
    "btn_artwork": "🖼 Copertina",
    "btn_report_track": "⚠️ Segnala problema",
    "track_report_sent": "✅ Grazie — la segnalazione è stata inviata al supporto.",
    "track_report_user_message": "L'utente ha segnalato questo brano (brano sbagliato / non corrisponde al link / altro problema).",
    "btn_favorite_add": "❤️ Preferiti",
    "btn_favorite_remove": "💔 Rimuovi dai preferiti",

    # --- search ---
    "prompt_search": "🔍 Invia il nome di un brano o artista:",
    "prompt_artist": "🎙 Invia il nome dell'artista:",
    "prompt_follow": "🔔 Invia il nome dell'artista da seguire:",
    "prompt_support": "💬 Scrivi il messaggio per il supporto:",
    "prompt_cancelled": "⏹ Input annullato.",
    "search_usage": "Uso:\n/search nome del brano o dell'artista",
    "search_empty": "Nessun risultato — prova con un'altra frase.",
    "search_header": "🔍 Risultati della ricerca per «{query}»:",
    "search_hit_line": "{index}. [{kind}] {name}{sub}",
    "search_kind_track": "Brano",
    "search_kind_album": "Album",
    "search_kind_playlist": "Playlist",
    "search_kind_artist": "Artista",

    # --- artist ---
    "artist_usage": "Uso:\n/artist nome dell'artista",
    "artist_not_found": "Artista «{name}» non trovato.",
    "artist_header": "🎤 {name}",
    "artist_top_header": "Brani migliori:",
    "artist_albums_header": "Album:",

    # --- quality ---
    "quality_hint_128": "Leggero — adatto se hai poco spazio",
    "quality_hint_192": "Equilibrato — buona qualità",
    "quality_hint_256": "Valore predefinito del bot",
    "quality_hint_320": "Il miglior MP3",
    "quality_hint_original": "Senza conversione — il file originale così com'è",
    "quality_status_kbps": "🎚 Qualità attuale: {value} kbps",
    "quality_status_original": "🎚 Qualità attuale: original (senza conversione)",
    "quality_status_footer": "Tocca uno dei pulsanti qui sotto.",
    "quality_set_kbps": "✅ Qualità impostata su {value} kbps.",
    "quality_set_original": "✅ Qualità impostata su original (senza conversione).",
    "quality_invalid": "Qualità non valida. Opzioni: 128 · 192 · 256 · 320 · original",

    # --- artist follow ---
    "follow_success": (
        "✅ Ora segui «{artist}» — ti avviso quando pubblica un nuovo album!"
    ),
    "unfollow_success": "🔕 Non segui più «{artist}».",
    "already_following": "Segui già «{artist}».",
    "not_following": "Non segui ancora nessun artista — tocca Segui artista per iniziare!",
    "following_header": "🎙 Artisti che segui:",
    "following_alerts_legend": "🔔 avvisi nuove uscite attivi · 🔕 silenziato (lo segui ancora)",
    "artist_alerts_muted": "🔕 Avvisi nuove uscite di {name} silenziati. Lo segui ancora; riattivali in /following.",
    "artist_alerts_unmuted": "🔔 Avvisi nuove uscite di {name} di nuovo attivi.",
    "btn_mute_artist_alerts": "🔕 Silenzia questo artista",
    "follow_usage": "Uso:\n/follow nome dell'artista",
    "btn_follow": "🔔 Segui {artist}",
    "btn_unfollow": "🔕 Non seguire più {artist}",
    "new_release_notification": (
        "🔔 Nuova uscita!\n"
        "\n"
        "🎤 {artist}\n"
        "💿 {album}{date_line}\n"
        "\n"
        "Premi il pulsante qui sotto per scaricare l'album 👇"
    ),
    "new_release_date_line": "\n📅 {date}",

    # --- main menu ---
    "menu_follow": "🔔 Segui artista",
    "menu_support": "💬 Supporto",
    "menu_search": "🔎 Cerca un brano",
    "menu_artist": "🎙 Esplora artista",
    "menu_quality": "🎛 Qualità audio",
    "cmd_browse": "Sfoglia per genere",
    "menu_browse": "🎼 Generi",
    "browse_header": "🎼 Scegli un genere per vedere i brani più ascoltati ora (classifiche Deezer):",
    "browse_btn_genres": "⬅️ Generi",
    "browse_empty": "Impossibile caricare la classifica {genre} ora. Riprova più tardi.",
    "browse_genre_header": "🎼 {genre} — brani top",
    "browse_btn_all": "⬇️ Scarica tutti e {count}",
    "menu_help": "📚 Guida completa",
    "menu_history": "🕐 Cronologia download",
    "menu_liked": "💖 Preferiti",
    "cmd_playlists": "Le tue playlist",
    "menu_playlists": "🎶 Playlist",
    "btn_add_playlist": "➕ Playlist",
    "upl_empty": "Non hai ancora playlist. Creane una, poi aggiungi brani con il pulsante ➕ Playlist sotto qualsiasi brano.",
    "upl_header": "🎶 Le tue playlist ({count}/{max})",
    "upl_btn_new": "➕ Nuova playlist",
    "upl_view_header": "🎶 {name}\n{count} brani · {visibility}",
    "upl_public": "pubblica",
    "upl_private": "privata",
    "upl_followers": "⭐ {count} follower",
    "upl_no_tracks": "Ancora nessun brano. Aggiungili con il pulsante ➕ Playlist sotto qualsiasi brano.",
    "upl_page": "Pagina {page}/{pages}",
    "upl_btn_download": "⬇️ Scarica tutto",
    "upl_btn_edit": "↕️ Modifica brani",
    "upl_btn_rename": "✏️ Rinomina",
    "upl_btn_make_private": "🔒 Rendi privata",
    "upl_btn_make_public": "🌐 Rendi pubblica",
    "upl_btn_share": "🔗 Condividi",
    "upl_btn_delete": "🗑 Elimina",
    "upl_btn_unfollow": "Smetti di seguire",
    "upl_btn_follow": "⭐ Segui",
    "upl_btn_all": "⬅️ Tutte le playlist",
    "upl_btn_remove": "✖️ Rimuovi",
    "upl_btn_done": "✅ Fatto",
    "upl_edit_header": "↕️ Modifica di {name}: sposta i brani con ⬆️ ⬇️ o rimuovili.",
    "upl_pick": "A quale playlist aggiungere questo brano?",
    "upl_not_found": "Playlist non trovata o privata.",
    "upl_name_empty": "Il nome non può essere vuoto. Invia un nome per la playlist.",
    "upl_limit_playlists": "Hai raggiunto il limite di {max} playlist. Eliminane una o passa a Premium.",
    "upl_track_expired": "Questo pulsante è scaduto. Riapri il brano e riprova.",
    "upl_track_exists": "Già in {name}.",
    "upl_limit_tracks": "Questa playlist è piena ({max} brani). Premium alza il limite.",
    "upl_track_added": "✅ {title} aggiunto a {name}.",
    "upl_renamed": "✅ Rinominata.",
    "upl_created": "✅ Creata {name}.",
    "upl_ask_name": "Invia un nome per la nuova playlist.",
    "upl_ask_rename": "Invia un nuovo nome per {name}.",
    "upl_share": "🔗 {name} ora è pubblica. Chiunque abbia questo link può aprirla e seguirla:\n{link}",
    "upl_btn_delete_yes": "🗑 Sì, elimina",
    "upl_btn_delete_no": "Annulla",
    "upl_delete_confirm": "Eliminare {name}? Non si può annullare.",
    "upl_deleted": "🗑 {name} eliminata.",
    "menu_top": "🔥 I più popolari",
    "menu_discover": "🎯 Per te",
    "menu_following": "🔔 I miei artisti",
    "menu_invite": "🎁 Invita un amico",
    "menu_premium": "💠 Premium",
    "menu_aboutme": "🤖 Info sul bot",
    "menu_cancel": "⛔ Annulla operazione in corso",
    "btn_stop": "⏹ Ferma",
    "btn_stop_ack": "Arresto in corso…",
    "menu_back": "🔙 Torna al menu",
    "menu_lang": "🌐 Lingua",
    "menu_admin": "🛠 Admin",
    "menu_admin_back": "🔙 Pannello admin",
    "admin_menu_text": "🛠 Pannello admin — scegli uno strumento:",
    "admin_stats": "📊 Statistiche",
    "admin_report": "📈 Dashboard",
    "admin_reports": "📋 Segnalazioni utenti",
    "admin_users": "👥 Utenti",
    "admin_creds": "🔑 Credenziali",
    "admin_cookies": "🍪 Cookie",
    "admin_export": "📤 Esporta",
    "admin_viplog": "🧪 Log VIP",
    "admin_broadcast": "📣 Broadcast",
    "admin_changelog": "✨ Changelog",
    "admin_channelid": "🆔 ID canale",
    "admin_grant": "➕ Grant",
    "admin_topup": "💰 Ricarica",
    "admin_user_music": "🎵 Musica utenti",
    "menu_submit_music": "📤 Invia brano",
    "menu_my_submissions": "📋 I miei invii",
    "admin_broadcast_usage": "Uso: /broadcast <messaggio>",
    "admin_grant_usage": "Uso: /grant <user_id> <premium|unlimited> <days>",
    "admin_topup_usage": "Uso: /topup <user_id> [amount]",
    "admin_channelid_usage": (
        "Inoltra qui un post del canale VIP (mantenendo il nome del mittente),\n"
        "oppure invia /channelid nel canale."
    ),
    "awiz_cancel": "❌ Annulla",
    "awiz_confirm": "✅ Conferma",
    "awiz_cancelled": "Annullato.",
    "awiz_invalid_user": "Non sembra un ID utente. Invia un numero, @username, o scegli sotto.",
    "awiz_pick_user": "A chi?\nInvia un ID o @username, oppure scegli un utente recente.",
    "awiz_grant_tier": "Grant per {user} — quale piano?",
    "awiz_tier_premium": "⭐ Premium",
    "awiz_tier_unlimited": "♾ Illimitato",
    "awiz_grant_days": "{user} → {tier}\nQuanti giorni?",
    "awiz_days_7": "7 giorni",
    "awiz_days_30": "30 giorni",
    "awiz_days_90": "90 giorni",
    "awiz_days_custom": "Personalizzato…",
    "awiz_grant_days_custom": "Invia il numero di giorni (es. 14).",
    "awiz_grant_confirm": "Concedere {tier} a {user} per {days} giorni?",
    "awiz_topup_amount": "Ricarica per {user} — quanti download extra?",
    "awiz_amt_default": "Predefinito ({amount})",
    "awiz_amt_custom": "Personalizzato…",
    "awiz_topup_amount_custom": "Invia il numero di download extra.",
    "awiz_topup_confirm": "Aggiungere +{amount} download oggi per {user}?",
    "awiz_broadcast_ask": "Invia il testo del broadcast nel prossimo messaggio.",
    "awiz_broadcast_empty": "Messaggio vuoto — invia il testo da inviare.",
    "awiz_broadcast_confirm": "Inviare questo a {count} utenti?\n\n{preview}",
    "awiz_broadcast_done": "Broadcast finito: inviati={sent}, falliti={failed}",
    "awiz_viplog_ask": "Stato log VIP:\n\n{status}\n\nInviare un messaggio di test al canale VIP?",
    "awiz_viplog_send": "🧪 Invia test",
    "awiz_reports_ask": "Segnalazioni — sfoglia l'elenco o invia un ID.",
    "awiz_reports_list": "📋 Elenco",
    "awiz_reports_id": "🔎 Inserisci ID",
    "awiz_reports_ask_id": "Invia l'ID della segnalazione (numero).",
    "awiz_reports_bad_id": "ID non valido. Invia un numero o torna indietro.",
    "awiz_user_ask": "Invia un ID o @username, oppure scegli un utente recente.",
    "awiz_channelid_ask": (
        "Inoltra qui un post del canale VIP (mantenendo il nome del mittente).\n"
        "Oppure invia /channelid nel canale."
    ),
    "awiz_channelid_need_forward": "Serve un post inoltrato dal canale. Inoltrane uno, o annulla.",
    "awiz_export_ask": "Esportare l'intero database in JSON?",
    "awiz_export_go": "📤 Esporta ora",

    # --- changelog broadcast ---
    "changelog_header": "✨ Novità di HiiT Radio",
    "changelog_admin_prompt": (
        "Dopo il riavvio ci sono note di changelog in attesa.\n"
        "Modificale se serve, poi Invia — avrai una scheda per lingua "
        "da rivedere, modificare, rigenerare o inviare separatamente. Oppure Salta per archiviare senza inviare."
    ),
    "changelog_admin_preview": "Anteprima note:\n{preview}",
    "changelog_btn_send": "✅ Invia changelog",
    "changelog_btn_edit": "✏️ Modifica note",
    "changelog_btn_skip": "⏭ Salta",
    "changelog_btn_regenerate": "🔄 Rigenera",
    "changelog_review_started": "Rivedi ogni lingua sotto. Invia, salta, modifica o rigenera per lingua.",
    "changelog_lang_card": "{lang_name} ({count} utenti)\n\n{header}\n\n{body}",
    "changelog_lang_sent": "✅ Inviato: {sent} ok, {failed} falliti.",
    "changelog_lang_skipped": "⏭ Saltato per {lang_name}.",
    "changelog_lang_regenerating": "⏳ Rigenerazione {lang_name}…",
    "changelog_lang_edit_prompt": "Invia il messaggio changelog in {lang_name} nella prossima risposta.",
    "changelog_lang_edit_saved": "✅ Testo {lang_name} aggiornato.",
    "changelog_lang_edit_empty": "Messaggio vuoto — invia il testo changelog in {lang_name}.",
    "changelog_lang_llm_failed": "Impossibile generare il testo per {lang_name}. Rigenera o modifica manualmente.",
    "changelog_all_done": (
        "Tutte le lingue gestite. Inviate: {sent_langs}, saltate: {skipped_langs}. "
        "Messaggi agli utenti: {sent} ok, {failed} falliti."
    ),
    "changelog_edit_prompt": (
        "Invia le note di changelog aggiornate nel prossimo messaggio.\n"
        "L’inglese va bene — l’LLM localizzerà per ogni utente.\n"
        "Il tuo messaggio sostituisce completamente le note in attesa."
    ),
    "changelog_edit_saved": "✅ Note aggiornate. Invia, modifica di nuovo o salta.",
    "changelog_edit_empty": "Messaggio vuoto — invia il testo delle note per sostituire il changelog.",
    "changelog_edit_failed": "Impossibile salvare le note. Riprova.",
    "changelog_generating": "⏳ Generazione changelog localizzati…",
    "changelog_done": "Invio changelog terminato: inviati={sent}, falliti={failed}",
    "changelog_skipped": "Changelog saltato. Le note in attesa sono state archiviate.",
    "changelog_empty": "Nessuna nota di changelog in attesa.",
    "changelog_llm_unavailable": (
        "Ci sono note di changelog, ma l'LLM non è configurato.\n"
        "Imposta LLM_API_KEY / LLM_API_BASE e riavvia — oppure salta per archiviare."
    ),
    "changelog_llm_failed": (
        "Impossibile generare il changelog con l'LLM. Le note restano in attesa."
    ),
    "changelog_busy": "Un invio changelog è già in corso.",
    "changelog_forbidden": "Solo l'admin può usarlo.",
    "changelog_btn_manual_new": "✍️ Nuovo changelog",
    "changelog_btn_skipped_list": "⏭ Changelog saltati ({count})",
    "changelog_skipped_header": "Changelog saltati ({count}) — pagina {page}/{pages}",
    "changelog_skipped_empty": "Nessun changelog saltato.",
    "changelog_skipped_line": "#{id} · {date} · {langs} · {preview}",
    "changelog_skipped_detail": "Changelog saltato #{id}\nData: {date}\nStato: {status}\nLingue: {langs}\n\n{notes}",
    "changelog_btn_summarize_all": "🧠 Riassumi tutto ({count})",
    "changelog_summarizing": "⏳ Riassunto di {count} changelog con l’LLM…",
    "changelog_summary_ready": "🧠 Riepilogo combinato di {count} changelog:\n\n{notes}\n\nTocca Rivedi e invia per localizzarlo per lingua. Appena una lingua viene inviata, i changelog uniti sono segnati come inviati.",
    "changelog_btn_summary_send": "📣 Rivedi e invia",
    "changelog_summary_failed": "Impossibile riassumere i changelog con l’LLM. Nulla è stato modificato.",
    "changelog_summary_expired": "Questo riepilogo è scaduto. Apri l’elenco degli ignorati e riassumi di nuovo.",
    "changelog_btn_skipped_send": "📣 Invia",
    "changelog_btn_skipped_delete": "🗑 Elimina",
    "changelog_btn_skipped_back": "⬅️ Indietro",
    "changelog_skipped_deleted": "Changelog saltato eliminato.",
    "changelog_skipped_not_found": "Changelog saltato non trovato.",
    "changelog_skipped_langs_all": "tutte le lingue",
    "changelog_skipped_status_skipped": "saltato",
    "changelog_skipped_status_partial": "inviato parzialmente",
    "changelog_skipped_reminder": "📌 Hai {count} changelog saltato/i. Apri Admin → Changelog per inviarli.",
    "changelog_manual_intro": (
        "Nessuna nota in CHANGELOG_PENDING.md.\n"
        "Tocca Nuovo changelog, oppure aggiungi note nel file repo e riavvia."
    ),
    "changelog_manual_prompt": (
        "Invia le note del changelog nel prossimo messaggio.\n"
        "L’inglese va bene — l’LLM localizzerà per ogni lingua.\n"
        "Rivedrai una scheda per lingua prima dell’invio."
    ),
    "changelog_manual_empty": "Messaggio vuoto — invia il testo del changelog.",
    "changelog_pending_admin_header": "Changelog in attesa (CHANGELOG_PENDING.md):",

    # --- user music submissions ---
    "usub_prompt_audio": "Invia un file audio o un documento MP3 per il tuo brano.",
    "usub_prompt_title": "Titolo del brano?",
    "usub_prompt_artist": "Nome dell’artista?",
    "usub_prompt_genre": "Scegli un genere:",
    "usub_prompt_genre_other": "Scrivi il genere:",
    "usub_prompt_artwork": "Invia la copertina (foto o file immagine).",
    "usub_submitted": "✅ Inviato per la revisione: {title} — {artist}",
    "usub_quota_max_pending": "Hai già 3 brani in attesa di revisione. Ritirane uno o attendi l’admin.",
    "usub_quota_daily": "Puoi inviare fino a 3 brani al giorno. Riprova domani.",
    "usub_bad_audio": "Non riesco a usare quel file. Invia un MP3 o un altro formato audio.",
    "usub_audio_too_large": "Il file è troppo grande (max {max_mb} MB).",
    "usub_bad_artwork": "Invia una foto o un’immagine per la copertina.",
    "usub_title_invalid": "Il titolo deve avere da 1 a 200 caratteri.",
    "usub_artist_invalid": "L’artista deve avere da 1 a 200 caratteri.",
    "usub_genre_invalid": "Il genere deve avere da 1 a 80 caratteri.",
    "usub_session_expired": "Sessione di caricamento scaduta — ricomincia dal menu.",
    "usub_meta_confirm": "Aggiungere questo brano alla libreria?\n🎵 {title}\n👤 {artist}",
    "usub_btn_meta_ok": "✅ Va bene",
    "usub_btn_meta_edit": "✏️ Modifica dati",
    "usub_btn_use_file_cover": "🖼 Usa la copertina del file",
    "usub_not_found": "Invio non trovato.",
    "usub_withdrawn": "Ritirato — non verrà esaminato.",
    "usub_no_artwork": "Nessuna copertina salvata.",
    "usub_my_header": "📋 I tuoi brani inviati",
    "usub_my_empty": "Ancora niente qui.",
    "usub_my_line": "• {title} — {artist} ({status})",
    "usub_detail": "🎵 {title}\n👤 {artist}\n🎼 {genre}\n📌 {status}",
    "usub_btn_submit": "📤 Inviane un altro",
    "usub_btn_my_list": "📋 I miei invii",
    "usub_btn_withdraw": "🗑 Ritira",
    "usub_status_pending": "In attesa di revisione",
    "usub_status_approved": "Approvato",
    "usub_status_rejected": "Rifiutato",
    "usub_status_withdrawn": "Ritirato",
    "usub_genre_pop": "Pop",
    "usub_genre_rock": "Rock",
    "usub_genre_hiphop": "Hip-Hop",
    "usub_genre_electronic": "Elettronica",
    "usub_genre_classical": "Classica",
    "usub_genre_jazz": "Jazz",
    "usub_genre_folk": "Folk",
    "usub_genre_metal": "Metal",
    "usub_genre_rnb": "R&B",
    "usub_genre_other": "Altro",
    "usub_admin_new": "🎵 Nuovo invio della community #{id}\n{title} — {artist}\nDa {user_id} {username}",
    "usub_admin_review": "Esamina",
    "usub_admin_queue_header": "Musica utenti in attesa ({count})",
    "usub_admin_queue_empty": "La coda è vuota.",
    "usub_admin_queue_line": "#{id} {title} — {artist} ({user})",
    "usub_admin_detail": "Invio #{id}\n{title} — {artist}\nGenere: {genre}\nStato: {status}\nUtente: {user_id} ({username})",
    "usub_admin_listen": "▶️ Ascolta",
    "usub_admin_artwork": "🖼 Copertina",
    "usub_admin_approve": "✅ Approva",
    "usub_admin_reject": "❌ Rifiuta",
    "usub_admin_back_queue": "📋 Coda",
    "usub_admin_approved_ok": "Approvato #{id} — ora è nella ricerca.",
    "usub_admin_reject_prompt": "Scegli un motivo o invia un breve messaggio:",
    "usub_admin_rejected_ok": "Rifiutato #{id}.",
    "usub_reject_low_quality": "Bassa qualità",
    "usub_reject_rights": "Diritti / copyright",
    "usub_reject_metadata": "Metadati errati",
    "usub_approved_user": "✅ Il tuo brano “{title}” è stato approvato — tutti possono cercarlo e scaricarlo.",
    "usub_approved_user_bonus": "✅ Il tuo brano “{title}” è stato approvato.\n+{bonus} download extra per oggi ({used}/{limit}).",
    "usub_rejected_user": "Il tuo invio “{title}” non è stato approvato.\nMotivo: {reason}",

    # --- language selection ---
    "lang_choose": "🌐 Scegli la lingua del bot:",
    "lang_set": "✅ Lingua impostata su {lang_name}.",
    "lang_name_fa": "فارسی",
    "lang_name_en": "English",
    "lang_name_fr": "Français",
    "lang_name_es": "Español",
    "lang_name_ru": "Русский",
    "lang_name_it": "Italiano",
    # --- admin ops (en fallback) ---
    'cmd_mix': 'Mix settimanale personale',
    'cmd_gift': 'Regala Premium a un amico',
    'cmd_terms': 'Termini e rimborsi',
    'cmd_paysupport': 'Aiuto per un pagamento',
    'cmd_payments': 'Elenco pagamenti Stars',
    'cmd_refund': 'Rimborsa un pagamento Stars',
    'menu_mix': '🎧 Mix settimanale',
    'menu_gift': '🎁 Regala Premium',
    'help_new_features': 'Novità:\n• Invia un vocale o un video e ti dico qual è la canzone\n• /mix — un mix personale ogni settimana\n• /gift — regala Premium a un amico\n• «Versione sbagliata?» sotto ogni brano mostra altre versioni',
    'btn_wrong_version': '🔀 Versione sbagliata?',
    'alt_searching': 'Cerco altre versioni…',
    'alt_header': 'Altre versioni di «{title}». Scegline una. La prima sostituzione è gratis.',
    'alt_none': "Non ho trovato un'altra versione di questo brano.",
    'recog_working': '🎧 Sto ascoltando…',
    'recog_found': '🎵 Sembra essere:\n{title} — {artist}',
    'recog_not_found': 'Non ho riconosciuto nessuna canzone in questa clip. Prova con 10–20 secondi e meno rumore di fondo.',
    'recog_too_large': 'Questo file è troppo grande. Invia una clip sotto i 20 MB.',
    'recog_rate_limited': "Hai identificato molte canzoni in quest'ora. Riprova un po' più tardi.",
    'recog_unavailable': 'Il riconoscimento delle canzoni non è disponibile ora. Riprova più tardi.',
    'btn_recog_download': '⬇️ Scarica',
    'mix_status_on': '🎧 Il tuo mix settimanale è attivo. Ogni settimana ti invierò consigli personali e le novità degli artisti che segui.',
    'mix_status_off': '🎧 Attiva il mix settimanale per ricevere, una volta a settimana, consigli personali e le novità degli artisti che segui.',
    'btn_mix_on': 'Attiva mix settimanale',
    'btn_mix_off': 'Disattiva mix settimanale',
    'mix_enabled': '✅ Mix settimanale attivo. Il primo è in arrivo.',
    'mix_disabled': 'Mix settimanale disattivato.',
    'mix_header': '🎧 Il tuo mix settimanale',
    'mix_new_releases': '🆕 Novità dagli artisti che segui:',
    'btn_mix_daily': '📅 Selezione giornaliera',
    'btn_mix_weekly': '🗓 Mix settimanale',
    'mix_status_daily': '🎧 La selezione giornaliera è attiva. Ogni giorno ti mando 5 brani in base a ciò che hai scaricato di recente.',
    'mix_set_daily': '✅ Selezione giornaliera attiva: 5 nuovi brani ogni giorno, in base ai tuoi download recenti.',
    'mix_set_weekly': '✅ Mix settimanale attivo: scelte personali e novità una volta a settimana.',
    'mix_header_daily': '🎧 I tuoi 5 brani di oggi',
    'mix_feedback_like': '👍 Ricevuto, altri brani così.',
    'mix_feedback_dislike': '👎 Ricevuto, eviterò brani simili.',
    'gift_intro': '🎁 Compra Premium per un amico. Riceverai un link da inviargli, che si attiva quando lo apre. Non serve che abbia già usato il bot.',
    'btn_gift_menu': '🎁 Regala Premium a un amico',
    'btn_gift_weekly': '🎁 Regalo di 7 giorni — {stars}⭐',
    'btn_gift_monthly': '🎁 Regalo di 30 giorni — {stars}⭐',
    'gift_bought': '🎁 Il tuo regalo di {days} giorni è pronto. Invia questo link al tuo amico. Funziona una sola volta:\n{link}',
    'btn_gift_share': '📤 Invia a un amico',
    'gift_share_text': 'Un regalo Premium per te su HiiT Radio 🎁',
    'gift_invalid': 'Questo link regalo non è valido o è stato rimborsato.',
    'gift_already_used': 'Questo regalo è già stato riscattato.',
    'gift_redeemed_buyer': '🎁 Il tuo regalo è appena stato riscattato.',
    'gift_revoked_recipient': "L'acquirente ha rimborsato un regalo Premium che avevi riscattato, quindi è stato rimosso.",
    'payment_delayed': "Il pagamento è andato a buon fine, ma la consegna è in ritardo. Verrà applicata automaticamente entro un'ora. Altrimenti usa /paysupport.",
    'payment_refunded_user': "↩️ Il tuo pagamento è stato rimborsato e l'acquisto è stato rimosso.",
    'premium_policy_note': 'Il pass giornaliero termina a mezzanotte, ora di Teheran. Termini: /terms · Aiuto pagamenti: /paysupport',
    'terms_text': "Termini di acquisto\n\n• Gli acquisti sono digitali e si pagano con Telegram Stars.\n• Il pass giornaliero aggiunge download solo per il giorno in corso. Quelli non usati terminano a mezzanotte, ora di Teheran.\n• Premium dura il numero di giorni indicato. Un link regalo funziona una volta e si attiva all'apertura.\n• Rimborsi: invia la richiesta con /paysupport. L'amministratore esamina ogni richiesta. Un rimborso rimuove l'acquisto, compreso un regalo già riscattato.\n• I vocali e i video inviati per riconoscere una canzone vengono passati a un servizio di riconoscimento esterno e questo bot non li conserva.\n• Il servizio dipende da terze parti e può cambiare o interrompersi.",
    'paysupport_intro': 'Scrivi nel prossimo messaggio cosa non ha funzionato con il pagamento.\n\nI tuoi pagamenti recenti:\n{payments}',
    'paysupport_none': 'Nessuno registrato.',
    'prompt_paysupport': 'Scrivi cosa non ha funzionato con il pagamento.',
    'paysupport_sent': "✅ Inviato all'amministratore. Riceverai la risposta qui.",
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
