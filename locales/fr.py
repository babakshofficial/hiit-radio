"""French (fr) locale strings for the HiiT Radio bot."""

STRINGS = {
    # --- generic ---
    "unknown": "Inconnu",

    # --- platforms ---
    "platform_spotify": "Spotify",
    "platform_apple": "Apple Music",
    "platform_youtube": "YouTube",
    "platform_soundcloud": "SoundCloud",
    "platform_deezer": "Deezer",
    "platform_shazam": "Shazam",
    "platform_cache": "Cache",
    "platform_community": "Communauté",

    # --- download buttons ---
    "btn_redownload": "🔄 Télécharger à nouveau : {label}",
    "btn_download_indexed": "{index}. Télécharger « {label} »",
    "btn_download": "Télécharger « {label} »",

    # --- start / help / about ---
    "start_friend_name": "cher ami",
    "start_text": (
        "Salut {name} ! 🎶\n\n"
        "Bienvenue sur HiiT Radio — le bot de téléchargement de musique sans limites !\n\n"
        "Envoie simplement un lien de titre, d'album ou de playlist "
        "(Spotify · Apple Music · Deezer · Shazam · YouTube · SoundCloud) "
        "ou écris le nom d'une chanson — je m'occupe du reste.\n\n"
        "Commence avec les boutons ci-dessous 👇"
    ),
    "cmd_start": "Ouvrir le menu principal",
    "cmd_search": "Rechercher un titre",
    "cmd_artist": "Parcourir un artiste",
    "cmd_follow": "Suivre un artiste",
    "cmd_following": "Artistes suivis",
    "cmd_history": "Historique des téléchargements",
    "cmd_liked": "Favoris",
    "cmd_top": "Titres populaires",
    "cmd_discover": "Recommandations pour toi",
    "cmd_quality": "Qualité audio",
    "cmd_premium": "Statut Premium",
    "cmd_invite": "Inviter un ami",
    "cmd_submit": "Envoyer ton morceau",
    "cmd_uploads": "Tes envois",
    "cmd_support": "Support",
    "cmd_lang": "Changer de langue",
    "cmd_help": "Guide du bot",
    "cmd_aboutme": "À propos de HiiT Radio",
    "cmd_stop": "Annuler le téléchargement",
    "cmd_admin": "Panneau admin",
    "cmd_stats": "Statistiques",
    "cmd_report": "Tableau de bord",
    "cmd_reports": "Signalements utilisateurs",
    "cmd_users": "Liste des utilisateurs",
    "cmd_user": "Fiche utilisateur",
    "cmd_export": "Exporter la base",
    "cmd_cookies": "État des cookies YouTube",
    "cmd_creds": "État des identifiants",
    "cmd_broadcast": "Message à tous",
    "cmd_grant": "Accorder Premium",
    "cmd_topup": "Recharger le quota",
    "cmd_supportend": "Fin de session support",

    "help_text": (
        "Comment ça marche ?\n\n"
        "1. Envoie un lien de titre, d'album ou de playlist\n"
        "   (Spotify · Apple Music · Deezer · Shazam · YouTube · SoundCloud)\n"
        "2. Ou écris le nom de la chanson et de l'artiste\n"
        "3. Utilise les boutons ci-dessous pour chercher, les artistes, la qualité, etc.\n"
        "4. Ou en inline : {bot_inline} nom du titre — dans n'importe quel chat\n\n"
        "Limite quotidienne gratuite : 10 téléchargements "
        "(premium : {premium_daily_limit}).\n"
        "Envoie /stop à tout moment pour arrêter un téléchargement."
    ),
    "aboutme_text": (
        "🎙 À propos de HiiT Radio\n"
        "\n"
        "C'est moi, {developer_name}, qui ai créé ce bot pour te simplifier "
        "le téléchargement de musique.\n"
        "\n"
        "📻 Chaîne : {channel}{developer_line}\n"
        "\n"
        "Qu'est-ce qu'il sait faire ?\n"
        "• Liens Spotify / Apple / Deezer / Shazam / YouTube / SoundCloud\n"
        "• Recherche et exploration d'artistes via les boutons du menu\n"
        "• Qualité audio depuis le menu\n"
        "• Suggestions personnalisées via Découvrir\n"
        "\n"
        "Une idée ou un bug ? Écris-moi — ça me fera plaisir 😊"
    ),
    "aboutme_developer_line": "\n💬 Développeur : {username}",

    # --- history ---
    "history_empty": (
        "Tu n'as encore rien téléchargé — envoie un titre et il apparaîtra ici 🎧"
    ),
    "history_header": "📜 Tes téléchargements récents :\n",

    # --- discover ---
    "discover_empty_history": (
        "Pour des suggestions personnalisées, télécharge d'abord quelques titres — "
        "puis lance /discover 🎧"
    ),
    "discover_not_configured": (
        "Les suggestions intelligentes ne sont pas actives pour le moment.\n"
        "Réessaie bientôt."
    ),
    "discover_preparing": "⏳ Je te prépare des suggestions...",
    "discover_llm_phase": "Je réfléchis à tes goûts...",
    "discover_resolve_phase": "Je retrouve les titres ({done}/{total})...",
    "discover_llm_error": (
        "Je n'ai pas réussi à proposer quelque chose — réessaie dans un instant 🙏"
    ),
    "discover_no_results": "Aucune nouvelle suggestion pour l'instant — réessaie plus tard.",
    "discover_header": "🎧 Sélection pour toi :\n",

    # --- cancel / jobs ---
    "cancel_ok": "⏹ Demande d'arrêt enregistrée — la tâche en cours va s'arrêter.",
    "cancel_ok_many": (
        "⏹ Demande d'arrêt enregistrée pour {count} tâches — elles vont s'arrêter."
    ),
    "cancel_no_job": "Aucune tâche active de ta part en ce moment.",
    "too_many_jobs": (
        "Tu ne peux pas lancer plus de {limit} tâches en même temps.\n"
        "Attends qu'elles se terminent ou arrête-les avec /stop."
    ),
    "download_cancelled": "Arrêté.",
    "work_cancelled": "Tâche annulée.",

    # --- preview ---
    "preview_caption": "🎧 Aperçu de 30 secondes",
    "preview_caption_title": "🎧 Aperçu de 30 secondes\n{title}",
    "preview_caption_full": "🎧 Aperçu de 30 secondes\n{title} — {artist}",

    # --- quota / tiers ---
    "rate_limit": (
        "Tu as atteint la limite de téléchargement — reviens dans {minutes} minutes 🙏"
    ),
    "tier_free": "Gratuit",
    "tier_premium": "Premium",
    "tier_unlimited": "Illimité",
    "quota_exceeded": (
        "Tu as atteint la limite de téléchargements du jour ({used}/{limit}) — "
        "formule : {tier}.\n"
        "Tu peux augmenter la limite du jour avec les Stars Telegram, "
        "passer en premium ou inviter 3 amis."
    ),

    # --- premium status ---
    "premium_status_title": "⭐ État de l'abonnement",
    "premium_plan": "Formule : {tier}",
    "premium_expires": "Expiration : {expires}",
    "premium_limit_unlimited": "Limite du jour : illimitée",
    "premium_limit_today": "Téléchargements aujourd'hui : {used}/{limit}",
    "premium_day": "Date : {day}",
    "premium_footer": (
        "Pass journalier : +{topup} téléchargements | "
        "Premium hebdo/mensuel : {premium_daily} par jour"
    ),

    # --- invite / referral ---
    "invite_status": (
        "🎁 Inviter un ami\n"
        "Progression : {toward}/{needed} (total confirmé : {credited})\n"
        "En attente d'adhésion à la chaîne : {pending}\n\n"
        "Pour chaque groupe de 3 nouveaux amis qui arrivent via ton lien et "
        "rejoignent la chaîne, tu reçois +{topup} téléchargements aujourd'hui.\n\n"
        "Lien d'invitation :\n{link}"
    ),
    "referral_topup_granted": (
        "🎉 Tes trois invitations sont complètes — +{amount} téléchargements ajoutés "
        "à ton compte aujourd'hui.\n"
        "Vois ta prochaine étape avec /invite."
    ),

    # --- payments ---
    "payment_failed": "Le paiement n'a pas abouti — réessaie depuis /premium.",
    "payment_already_processed": "Ce paiement a déjà été appliqué.",
    "payment_bonus_ok": "✅ +{amount} téléchargements activés pour aujourd'hui ({day}).",
    "payment_premium_ok": "✅ Ton abonnement {tier} est actif jusqu'au {expires}.",
    "btn_buy_daypass": "🔓 +{amount} téléchargements aujourd'hui — {stars}⭐",
    "btn_buy_weekly": "⭐ Premium 7 jours — {stars}⭐",
    "btn_buy_monthly": "⭐ Premium 30 jours — {stars}⭐",
    "btn_invite": "🎁 Inviter un ami",

    # --- admin grants ---
    "grant_ok": "✅ Utilisateur {user_id} : {tier} jusqu'au {expires}",
    "topup_ok": "✅ Utilisateur {user_id} : +{amount} pour {day}",
    "grant_user_notice": (
        "🎁 Tu as reçu {days} jours de {tier}, actif jusqu'au {expires}.\n"
        "Envoie un titre quand tu veux."
    ),
    "topup_user_notice": (
        "🎁 +{amount} téléchargements extra ont été ajoutés à ton compte pour aujourd'hui ({day})."
    ),
    "grant_notify_failed": (
        "⚠️ Impossible d'écrire à l'utilisateur — il doit peut-être d'abord lancer le bot."
    ),

    # --- download flow ---
    "searching": "⏳ Je cherche ton titre...",
    "downloading": "⏳ Téléchargement en cours...",
    "metadata_not_found": (
        "Aucun résultat — renvoie le lien ou le nom du titre 🙏"
    ),
    "not_music_query": (
        "Ça ne ressemble pas à un nom de titre — envoie un lien musical "
        "ou « artiste - titre »"
    ),
    "collection_not_found": (
        "Je n'ai pas reconnu cet album ou cette playlist — vérifie le lien et renvoie-le."
    ),
    "send_failed": "L'envoi du titre a échoué — réessaie s'il te plaît 🙏",
    "download_not_found": (
        "Version complète introuvable — essaie peut-être avec un autre nom."
    ),
    "download_not_available": (
        "Ce titre n’est pas encore sur nos sources. Si tu as un lien YouTube ou SoundCloud, envoie-le directement."
    ),
    "download_fail_network": "Problème de connexion — réessaie dans une minute.",
    "download_fail_bot_check": (
        "Le téléchargement a échoué — réessaie dans un instant ou envoie un autre nom."
    ),
    "download_fail_timeout": (
        "Le téléchargement a été trop long et a été interrompu — réessaie s'il te plaît 🙏"
    ),
    "download_fail_invalid": (
        "Le fichier n'a pas été téléchargé correctement — essaie un autre lien ou nom."
    ),
    "record_not_found": "Cet élément ne figure pas dans ton historique.",
    "songs_not_found": "Aucun titre trouvé — essaie un autre nom.",

    # --- similar ---
    "similar_preparing": "⏳ Je cherche des titres similaires...",
    "similar_llm_phase": "Recherche de titres similaires...",
    "similar_resolve_phase": "Préparation de la liste ({done}/{total})...",
    "similar_header": "🎧 Similaire à « {title} » :\n",
    "similar_header_with_artist": "🎧 Similaire à « {title} — {artist} » :\n",
    "similar_not_found": "Aucun titre similaire trouvé — réessaie plus tard.",
    "nearby_header": "🎧 Proche de « {title} » — choisis-en un :\n",
    "nearby_header_with_artist": "🎧 Proche de « {title} — {artist} » — choisis-en un :\n",

    # --- favorites ---
    "liked_empty": "Tu n'as encore rien ajouté à tes favoris ❤️",
    "liked_header": "❤️ Tes favoris :\n",
    "favorite_added": "Ajouté aux favoris : {title}",
    "favorite_removed": "Retiré des favoris : {title}",
    "favorite_missing": "Ce titre n'a pas été trouvé pour les favoris.",

    # --- top ---
    "top_header": "🏆 Les plus populaires ({period}) :\n",
    "top_empty": "Pas encore de statistiques pour cette période.",
    "top_artists_header": "🎤 Artistes les plus populaires ({period}) :\n",
    "chart_stats": "· meilleur #{peak} · {weeks} sem.",
    "chart_legend": "▲▼ évolution par rapport à la période précédente · 🆕 nouvelle entrée",
    "chart_tab_songs": "🎵 Titres",
    "chart_tab_artists": "🎤 Artistes",
    "top_period_day": "24 heures",
    "top_period_week": "semaine",
    "top_period_all": "tous les temps",
    "cmd_new": "Nouveautés",
    "menu_new_releases": "🆕 Nouveautés",
    "new_releases_header": "🆕 Nouveautés ({days} derniers jours) des artistes suivis et des artistes les plus écoutés de la semaine :",
    "new_releases_loading": "⏳ Collecte des nouveautés… réessayez /new dans une minute.",
    "new_releases_empty": "Aucune nouveauté ces {days} derniers jours chez les artistes suivis ou populaires. Suivez des artistes avec /follow pour les voir ici.",

    # --- lyrics / artwork ---
    "lyrics_not_found": "Paroles introuvables pour ce titre.",
    "lyrics_header": "📝 {title}\n\n",
    "lyrics_header_with_artist": "📝 {title} — {artist}\n\n",
    "artwork_not_found": "Pochette introuvable pour ce titre.",
    "artwork_sending": "Préparation de la pochette...",

    # --- picks / inline ---
    "pick_expired": "Cette sélection a expiré — relance une recherche.",
    "pick_expired_short": "Cette sélection a expiré — réessaie.",
    "more_by_artist": "🎵 Plus de titres de {artist} :\n",
    "inline_description": "{artist} — touche pour télécharger",

    # --- channel gate ---
    "gate_denied": (
        "Pour utiliser le bot, rejoins d'abord la chaîne @{channel} 🙏\n\n"
        "https://t.me/{channel}\n\n"
        "Une fois inscrit, réessaie."
    ),
    "gate_alert": "Rejoins d'abord la chaîne.",

    # --- playlists ---
    "playlist_empty": "Aucun titre trouvé dans cette collection.",
    "playlist_default_name": "Playlist",
    "playlist_start": (
        "📋 Début du téléchargement : {name}\n"
        "Nombre : {total} titres\n\n"
        "/stop pour arrêter la tâche en cours"
    ),
    "playlist_capped": (
        "Cette playlist contient {original} titres. J'enverrai seulement les {limit} premiers."
    ),
    "playlist_cancelled": "Arrêté. Envoyés : {sent}/{total}",
    "playlist_rate_limited": (
        "Limite de débit ({minutes} minutes). Envoyés : {sent}/{total}"
    ),
    "playlist_summary": "Envoyés : {sent}/{total}",
    "playlist_summary_failed": "Envoyés : {sent}/{total} | Échecs : {failed}",
    "playlist_zip_sending": "📦 Création du ZIP ({count} titres) — {name}...",
    "playlist_zip_caption": "📦 {name} — {count} titres",

    # --- progress ---
    "progress_update": "📥 {label} {bar} {pct}%{counter}{detail_line}{eta_line}",
    "progress_counter": " — titre {current} sur {total}",
    "progress_eta": "\n⏳ environ {m}:{s:02d}",
    "progress_done": "✅ {label} terminé.",
    "progress_done_with_summary": "✅ {label} terminé.\n{summary}",
    "progress_fail": "❌ {label} a échoué.",
    "progress_fail_with_reason": "❌ {label} a échoué.\n{reason}",
    "progress_label_track": "Titre",
    "progress_label_download": "Téléchargement",
    "progress_label_playlist": "Playlist",
    "progress_label_similar": "Similaires",
    "progress_label_lyrics": "Paroles",
    "progress_label_discover": "Découvrir",
    "progress_searching": "Recherche...",
    "progress_searching_n": "Recherche ({current}/{total})...",
    "progress_downloading": "Téléchargement...",
    "progress_downloading_audio": "Téléchargement de l'audio...",
    "progress_preparing_link": "Préparation du lien...",
    "progress_starting_download": "Démarrage du téléchargement...",
    "progress_tagging": "Tags et pochette...",
    "progress_sending": "Envoi vers Telegram...",
    "progress_ready": "Prêt",
    "progress_cache_fast": "Envoi rapide depuis le cache...",
    "progress_ready_send": "Prêt à envoyer vers Telegram...",
    "progress_search_download": "Recherche et téléchargement...",
    "progress_preparing": "Préparation...",
    "progress_fetching_lyrics": "Récupération des paroles...",

    # --- error reporting ---
    "error_report_button": "📩 Signaler au support",
    "error_retry_button": "🔄 Réessayer",
    "error_retrying": "🔄 Nouvelle tentative...",
    "error_retry_unavailable": (
        "Impossible de réessayer pour cette erreur — renvoie le lien ou le nom du titre."
    ),
    "error_report_sent": "\n\n✅ Ton signalement a été envoyé. Merci !",
    "error_report_already_sent": "Cette erreur a déjà été signalée.",
    "error_report_rate_limited": "Limite de signalements atteinte — réessaie demain.",

    # --- support chat ---
    "support_admin_prompt": (
        "Mode réponse actif — signalement #{report_id} (utilisateur {user_id})\n"
        "Tout message que tu envoies va directement à l'utilisateur.\n"
        "Fin de la conversation : /supportend"
    ),
    "support_user_message": (
        "📩 Message du support HiiT Radio\n\n"
        "{admin_text}\n\n"
        "Pour répondre : /support ton message"
    ),
    "support_user_opened": (
        "Le support t'a contacté au sujet de ton signalement d'erreur.\n"
        "Utilise /support pour répondre — les autres messages servent toujours "
        "à télécharger de la musique."
    ),
    "support_user_closed": (
        "La conversation avec le support est terminée. "
        "Si tu as encore un problème, envoie un nouveau signalement."
    ),
    "support_no_thread": (
        "Tu n'as pas de conversation active avec le support.\n"
        "Utilise d'abord le bouton « 📩 Signaler au support » sur un message d'erreur ; "
        "après la réponse du support, tu pourras écrire avec /support."
    ),
    "support_usage": (
        "Utilisation : /support ton message\n"
        "Cela fonctionne seulement si le support a répondu à ton signalement."
    ),
    "support_admin_usage": (
        "Tu es administrateur.\n"
        "• Appuie sur « Répondre » sur un signalement, puis tout message texte "
        "part vers l'utilisateur\n"
        "• Fin : /supportend"
    ),
    "support_empty_message": "Message vide — écris du texte après /support.",
    "support_sent_admin": "✅ Message envoyé à l'utilisateur {user_id}.",
    "support_sent_user": "✅ Ton message est bien arrivé au support.",
    "support_forward_to_admin": (
        "💬 Réponse de l'utilisateur ({user_label}) — signalement #{report_id}\n\n{text}"
    ),
    "support_send_failed_blocked": "Envoi échoué — l'utilisateur a bloqué le bot.",
    "support_send_failed": "Envoi échoué — réessaie plus tard.",
    "support_thread_ended_admin": "Conversation #{thread_id} fermée.",
    "support_thread_ended_no_open": "Aucune conversation ouverte.",
    "support_reply_button": "💬 Répondre à l'utilisateur",
    "support_end_button": "⏹ Terminer la conversation",
    "support_report_not_found": "Signalement introuvable ou pas encore envoyé.",

    # --- cookies (admin) ---
    "cookies_status_title": "🍪 État des cookies YouTube",
    "cookies_state_ok": "sain",
    "cookies_state_bad": "défectueux",
    "cookies_status_state": "État : {state}",
    "cookies_status_detail": "Détails : {detail}",
    "cookies_status_path": "Chemin : {path}",
    "cookies_status_updated": "Dernière mise à jour : {updated}",
    "cookies_status_footer": (
        "Pour mettre à jour, envoie ici le fichier cookies.txt en pièce jointe "
        "(export Netscape depuis un navigateur connecté à youtube.com)."
    ),
    "cookies_accepted": "✅ cookies.txt mis à jour.\nDétails : {detail}",
    "cookies_accepted_backup": (
        "\nLa version précédente a été enregistrée dans cookies.txt.bak."
    ),
    "cookies_rejected": (
        "❌ Ce fichier de cookies n'est pas valide et n'a pas été enregistré.\n"
        "Détails : {detail}\n\n"
        "Refais l'export Netscape en étant connecté à youtube.com."
    ),
    "cookies_too_large": "❌ Le fichier est trop volumineux (plus de {limit_kb} Ko).",

    # --- track action buttons ---
    "btn_more_by_artist": "Plus de titres",
    "btn_similar": "Titres similaires",
    "btn_lyrics": "Paroles",
    "btn_artwork": "🖼 Pochette",
    "btn_report_track": "⚠️ Signaler un problème",
    "track_report_sent": "✅ Merci — ton signalement a été envoyé au support.",
    "track_report_user_message": "L'utilisateur a signalé ce titre (mauvais morceau / ne correspond pas au lien / autre problème).",
    "btn_favorite_add": "❤️ Favori",
    "btn_favorite_remove": "💔 Retirer des favoris",

    # --- search ---
    "prompt_search": "🔍 Envoie un titre ou un nom d'artiste :",
    "prompt_artist": "🎙 Envoie le nom de l'artiste :",
    "prompt_follow": "🔔 Envoie le nom de l'artiste à suivre :",
    "prompt_support": "💬 Écris ton message pour le support :",
    "prompt_cancelled": "⏹ Saisie annulée.",
    "search_usage": "Utilisation :\n/search nom du titre ou de l'artiste",
    "search_empty": "Aucun résultat — essaie une autre formulation.",
    "search_header": "🔍 Résultats de recherche pour « {query} » :",
    "search_hit_line": "{index}. [{kind}] {name}{sub}",
    "search_kind_track": "Titre",
    "search_kind_album": "Album",
    "search_kind_playlist": "Playlist",
    "search_kind_artist": "Artiste",

    # --- artist ---
    "artist_usage": "Utilisation :\n/artist nom de l'artiste",
    "artist_not_found": "Artiste « {name} » introuvable.",
    "artist_header": "🎤 {name}",
    "artist_top_header": "Meilleurs titres :",
    "artist_albums_header": "Albums :",

    # --- quality ---
    "quality_hint_128": "Léger — idéal si tu manques d'espace",
    "quality_hint_192": "Équilibré — bonne qualité",
    "quality_hint_256": "Valeur par défaut du bot",
    "quality_hint_320": "Meilleur MP3",
    "quality_hint_original": "Sans conversion — le fichier source tel quel",
    "quality_status_kbps": "🎚 Qualité actuelle : {value} kbps",
    "quality_status_original": "🎚 Qualité actuelle : original (sans conversion)",
    "quality_status_footer": "Appuie sur un des boutons ci-dessous.",
    "quality_set_kbps": "✅ Qualité réglée sur {value} kbps.",
    "quality_set_original": "✅ Qualité réglée sur original (sans conversion).",
    "quality_invalid": "Qualité invalide. Options : 128 · 192 · 256 · 320 · original",

    # --- artist follow ---
    "follow_success": (
        "✅ Tu suis maintenant « {artist} » — je te préviens dès qu'un nouvel album sort !"
    ),
    "unfollow_success": "🔕 Tu ne suis plus « {artist} ».",
    "already_following": "Tu suis déjà « {artist} ».",
    "not_following": "Tu ne suis encore aucun artiste — appuie sur Suivre un artiste !",
    "following_header": "🎙 Artistes suivis :",
    "following_alerts_legend": "🔔 alertes de sorties activées · 🔕 en sourdine (vous le suivez toujours)",
    "artist_alerts_muted": "🔕 Alertes de sorties de {name} en sourdine. Vous le suivez toujours ; réactivez-les dans /following.",
    "artist_alerts_unmuted": "🔔 Alertes de sorties de {name} réactivées.",
    "btn_mute_artist_alerts": "🔕 Couper les alertes de cet artiste",
    "follow_usage": "Utilisation :\n/follow nom de l'artiste",
    "btn_follow": "🔔 Suivre {artist}",
    "btn_unfollow": "🔕 Ne plus suivre {artist}",
    "new_release_notification": (
        "🔔 Nouvelle sortie !\n"
        "\n"
        "🎤 {artist}\n"
        "💿 {album}{date_line}\n"
        "\n"
        "Appuie sur le bouton ci-dessous pour télécharger l'album 👇"
    ),
    "new_release_date_line": "\n📅 {date}",

    # --- main menu ---
    "menu_follow": "🔔 Suivre un artiste",
    "menu_support": "💬 Support",
    "menu_search": "🔎 Rechercher un titre",
    "menu_artist": "🎙 Explorer un artiste",
    "menu_quality": "🎛 Qualité audio",
    "cmd_browse": "Parcourir par genre",
    "menu_browse": "🎼 Genres",
    "browse_header": "🎼 Choisissez un genre pour voir ses titres les plus écoutés en ce moment (classements Deezer) :",
    "browse_btn_genres": "⬅️ Genres",
    "browse_empty": "Impossible de charger le classement {genre} pour l’instant. Réessayez plus tard.",
    "browse_genre_header": "🎼 {genre} — meilleurs titres",
    "browse_btn_all": "⬇️ Tout télécharger ({count})",
    "menu_help": "📚 Guide complet",
    "menu_history": "🕐 Historique",
    "menu_liked": "💖 Favoris",
    "cmd_playlists": "Vos playlists",
    "menu_playlists": "🎶 Playlists",
    "btn_add_playlist": "➕ Playlist",
    "upl_empty": "Vous n’avez pas encore de playlist. Créez-en une, puis ajoutez des titres avec le bouton ➕ Playlist sous n’importe quel morceau.",
    "upl_header": "🎶 Vos playlists ({count}/{max})",
    "upl_btn_new": "➕ Nouvelle playlist",
    "upl_view_header": "🎶 {name}\n{count} titres · {visibility}",
    "upl_public": "publique",
    "upl_private": "privée",
    "upl_followers": "⭐ {count} abonnés",
    "upl_no_tracks": "Aucun titre pour l’instant. Ajoutez des titres avec le bouton ➕ Playlist sous n’importe quel morceau.",
    "upl_page": "Page {page}/{pages}",
    "upl_btn_download": "⬇️ Tout télécharger",
    "upl_btn_edit": "↕️ Modifier les titres",
    "upl_btn_rename": "✏️ Renommer",
    "upl_btn_make_private": "🔒 Rendre privée",
    "upl_btn_make_public": "🌐 Rendre publique",
    "upl_btn_share": "🔗 Partager",
    "upl_btn_delete": "🗑 Supprimer",
    "upl_btn_unfollow": "Ne plus suivre",
    "upl_btn_follow": "⭐ Suivre",
    "upl_btn_all": "⬅️ Toutes les playlists",
    "upl_btn_remove": "✖️ Retirer",
    "upl_btn_done": "✅ Terminé",
    "upl_edit_header": "↕️ Modification de {name} : déplacez les titres avec ⬆️ ⬇️ ou retirez-les.",
    "upl_pick": "Ajouter ce titre à quelle playlist ?",
    "upl_not_found": "Playlist introuvable ou privée.",
    "upl_name_empty": "Le nom ne peut pas être vide. Envoyez un nom pour la playlist.",
    "upl_limit_playlists": "Vous avez atteint la limite de {max} playlists. Supprimez-en une ou passez à Premium.",
    "upl_track_expired": "Ce bouton a expiré. Rouvrez le titre et réessayez.",
    "upl_track_exists": "Déjà dans {name}.",
    "upl_limit_tracks": "Cette playlist est pleine ({max} titres). Premium augmente la limite.",
    "upl_track_added": "✅ {title} ajouté à {name}.",
    "upl_renamed": "✅ Renommée.",
    "upl_created": "✅ {name} créée.",
    "upl_ask_name": "Envoyez un nom pour la nouvelle playlist.",
    "upl_ask_rename": "Envoyez un nouveau nom pour {name}.",
    "upl_share": "🔗 {name} est maintenant publique. Toute personne avec ce lien peut l’ouvrir et la suivre :\n{link}",
    "upl_btn_delete_yes": "🗑 Oui, supprimer",
    "upl_btn_delete_no": "Annuler",
    "upl_delete_confirm": "Supprimer {name} ? C’est irréversible.",
    "upl_deleted": "🗑 {name} supprimée.",
    "menu_top": "🔥 Les plus populaires",
    "menu_discover": "🎯 Pour toi",
    "menu_following": "🔔 Mes artistes",
    "menu_invite": "🎁 Inviter un ami",
    "menu_premium": "💠 Premium",
    "menu_aboutme": "🤖 À propos du bot",
    "menu_cancel": "⛔ Annuler la tâche en cours",
    "btn_stop": "⏹ Arrêter",
    "btn_stop_ack": "Arrêt en cours…",
    "menu_back": "🔙 Retour au menu",
    "menu_lang": "🌐 Langue",
    "menu_admin": "🛠 Admin",
    "menu_admin_back": "🔙 Panneau admin",
    "admin_menu_text": "🛠 Panneau admin — choisis un outil :",
    "admin_stats": "📊 Stats",
    "admin_report": "📈 Tableau de bord",
    "admin_reports": "📋 Rapports utilisateurs",
    "admin_users": "👥 Utilisateurs",
    "admin_creds": "🔑 Identifiants",
    "admin_cookies": "🍪 Cookies",
    "admin_export": "📤 Export",
    "admin_viplog": "🧪 Journal VIP",
    "admin_broadcast": "📣 Diffusion",
    "admin_changelog": "✨ Changelog",
    "admin_channelid": "🆔 ID canal",
    "admin_grant": "➕ Accorder",
    "admin_topup": "💰 Recharge",
    "admin_user_music": "🎵 Musique utilisateurs",
    "menu_submit_music": "📤 Envoyer un titre",
    "menu_my_submissions": "📋 Mes envois",
    "admin_broadcast_usage": "Usage : /broadcast <message>",
    "admin_grant_usage": "Usage : /grant <user_id> <premium|unlimited> <days>",
    "admin_topup_usage": "Usage : /topup <user_id> [amount]",
    "admin_channelid_usage": (
        "Transfère ici un message du canal VIP (en gardant le nom de l'expéditeur),\n"
        "ou envoie /channelid dans ce canal."
    ),
    "awiz_cancel": "❌ Annuler",
    "awiz_confirm": "✅ Confirmer",
    "awiz_cancelled": "Annulé.",
    "awiz_invalid_user": "Ce n'est pas un ID utilisateur. Envoie un numéro, @username, ou choisis ci-dessous.",
    "awiz_pick_user": "Pour qui ?\nEnvoie un ID ou @username, ou choisis un utilisateur récent.",
    "awiz_grant_tier": "Accorder à {user} — quel forfait ?",
    "awiz_tier_premium": "⭐ Premium",
    "awiz_tier_unlimited": "♾ Illimité",
    "awiz_grant_days": "{user} → {tier}\nCombien de jours ?",
    "awiz_days_7": "7 jours",
    "awiz_days_30": "30 jours",
    "awiz_days_90": "90 jours",
    "awiz_days_custom": "Personnalisé…",
    "awiz_grant_days_custom": "Envoie le nombre de jours (ex. 14).",
    "awiz_grant_confirm": "Accorder {tier} à {user} pour {days} jours ?",
    "awiz_topup_amount": "Recharge pour {user} — combien de téléchargements en plus ?",
    "awiz_amt_default": "Défaut ({amount})",
    "awiz_amt_custom": "Personnalisé…",
    "awiz_topup_amount_custom": "Envoie le nombre de téléchargements extra.",
    "awiz_topup_confirm": "Ajouter +{amount} téléchargements aujourd'hui pour {user} ?",
    "awiz_broadcast_ask": "Envoie le texte de la diffusion dans le prochain message.",
    "awiz_broadcast_empty": "Message vide — envoie le texte à diffuser.",
    "awiz_broadcast_confirm": "Envoyer ceci à {count} utilisateurs ?\n\n{preview}",
    "awiz_broadcast_done": "Diffusion terminée : envoyés={sent}, échecs={failed}",
    "awiz_viplog_ask": "État du journal VIP :\n\n{status}\n\nEnvoyer un message test au canal VIP ?",
    "awiz_viplog_send": "🧪 Envoyer le test",
    "awiz_reports_ask": "Rapports utilisateurs — parcourir la liste, ou envoyer un ID.",
    "awiz_reports_list": "📋 Parcourir",
    "awiz_reports_id": "🔎 Saisir l'ID",
    "awiz_reports_ask_id": "Envoie l'ID du rapport (nombre).",
    "awiz_reports_bad_id": "ID invalide. Envoie un nombre, ou reviens en arrière.",
    "awiz_user_ask": "Envoie un ID ou @username, ou choisis un utilisateur récent.",
    "awiz_channelid_ask": (
        "Transfère ici un post du canal VIP (en gardant le nom de l'expéditeur).\n"
        "Ou envoie /channelid dans ce canal."
    ),
    "awiz_channelid_need_forward": "J'ai besoin d'un post transféré du canal. Transfère-en un, ou annule.",
    "awiz_export_ask": "Exporter toute la base en JSON ?",
    "awiz_export_go": "📤 Exporter",

    # --- changelog broadcast ---
    "changelog_header": "✨ Nouveautés HiiT Radio",
    "changelog_admin_prompt": (
        "Des notes de changelog étaient en attente après le redémarrage.\n"
        "Modifie-les si besoin, puis Envoie — tu auras une carte par langue "
        "à relire, modifier, régénérer ou envoyer séparément. Ou Ignore pour archiver sans envoyer."
    ),
    "changelog_admin_preview": "Aperçu des notes :\n{preview}",
    "changelog_btn_send": "✅ Envoyer le changelog",
    "changelog_btn_edit": "✏️ Modifier les notes",
    "changelog_btn_skip": "⏭ Ignorer",
    "changelog_btn_regenerate": "🔄 Régénérer",
    "changelog_review_started": "Relis chaque langue ci-dessous. Envoie, ignore, modifie ou régénère par langue.",
    "changelog_lang_card": "{lang_name} ({count} utilisateurs)\n\n{header}\n\n{body}",
    "changelog_lang_sent": "✅ Envoyé : {sent} ok, {failed} échecs.",
    "changelog_lang_skipped": "⏭ Ignoré pour {lang_name}.",
    "changelog_lang_regenerating": "⏳ Régénération de {lang_name}…",
    "changelog_lang_edit_prompt": "Envoie le message changelog {lang_name} dans ta prochaine réponse.",
    "changelog_lang_edit_saved": "✅ Texte {lang_name} mis à jour.",
    "changelog_lang_edit_empty": "Message vide — envoie le texte changelog {lang_name}.",
    "changelog_lang_llm_failed": "Impossible de générer le texte pour {lang_name}. Régénère ou modifie à la main.",
    "changelog_all_done": (
        "Toutes les langues traitées. Envoyées : {sent_langs}, ignorées : {skipped_langs}. "
        "Messages utilisateurs : {sent} ok, {failed} échecs."
    ),
    "changelog_edit_prompt": (
        "Envoie les notes de changelog mises à jour dans ton prochain message.\n"
        "L’anglais convient — le LLM localisera pour chaque utilisateur.\n"
        "Ton message remplace entièrement les notes en attente."
    ),
    "changelog_edit_saved": "✅ Notes mises à jour. Envoie, modifie à nouveau, ou ignore.",
    "changelog_edit_empty": "Message vide — envoie le texte des notes pour remplacer le changelog.",
    "changelog_edit_failed": "Impossible d’enregistrer les notes. Réessaie.",
    "changelog_generating": "⏳ Génération des changelogs localisés…",
    "changelog_done": "Diffusion du changelog terminée : envoyés={sent}, échecs={failed}",
    "changelog_skipped": "Changelog ignoré. Les notes en attente ont été archivées.",
    "changelog_empty": "Aucune note de changelog en attente.",
    "changelog_llm_unavailable": (
        "Des notes de changelog sont en attente, mais le LLM n’est pas configuré.\n"
        "Définis LLM_API_KEY / LLM_API_BASE puis redémarre — ou ignore pour archiver."
    ),
    "changelog_llm_failed": (
        "Impossible de générer le changelog avec le LLM. Les notes restent en place."
    ),
    "changelog_busy": "Une diffusion de changelog est déjà en cours.",
    "changelog_forbidden": "Réservé à l’admin.",
    "changelog_btn_manual_new": "✍️ Nouveau changelog",
    "changelog_btn_skipped_list": "⏭ Changelogs ignorés ({count})",
    "changelog_skipped_header": "Changelogs ignorés ({count}) — page {page}/{pages}",
    "changelog_skipped_empty": "Aucun changelog ignoré.",
    "changelog_skipped_line": "#{id} · {date} · {langs} · {preview}",
    "changelog_skipped_detail": "Changelog ignoré #{id}\nDate : {date}\nStatut : {status}\nLangues : {langs}\n\n{notes}",
    "changelog_btn_summarize_all": "🧠 Tout résumer ({count})",
    "changelog_summarizing": "⏳ Résumé de {count} changelogs avec le LLM…",
    "changelog_summary_ready": "🧠 Résumé combiné de {count} changelogs :\n\n{notes}\n\nAppuyez sur Vérifier et envoyer pour le localiser par langue. Dès qu’une langue est envoyée, les changelogs fusionnés sont marqués comme envoyés.",
    "changelog_btn_summary_send": "📣 Vérifier et envoyer",
    "changelog_summary_failed": "Impossible de résumer les changelogs avec le LLM. Rien n’a été modifié.",
    "changelog_summary_expired": "Ce résumé a expiré. Ouvrez la liste des ignorés et relancez le résumé.",
    "changelog_btn_skipped_send": "📣 Diffuser",
    "changelog_btn_skipped_delete": "🗑 Supprimer",
    "changelog_btn_skipped_back": "⬅️ Retour",
    "changelog_skipped_deleted": "Changelog ignoré supprimé.",
    "changelog_skipped_not_found": "Changelog ignoré introuvable.",
    "changelog_skipped_langs_all": "toutes les langues",
    "changelog_skipped_status_skipped": "ignoré",
    "changelog_skipped_status_partial": "envoyé partiellement",
    "changelog_skipped_reminder": "📌 Tu as {count} changelog(s) ignoré(s). Ouvre Admin → Changelog pour les diffuser.",
    "changelog_manual_intro": (
        "Aucune note en attente dans CHANGELOG_PENDING.md.\n"
        "Appuie sur Nouveau changelog, ou ajoute des notes dans le fichier repo et redémarre."
    ),
    "changelog_manual_prompt": (
        "Envoie les notes de changelog dans ton prochain message.\n"
        "L’anglais convient — le LLM localisera pour chaque langue.\n"
        "Tu reliras une carte par langue avant l’envoi."
    ),
    "changelog_manual_empty": "Message vide — envoie le texte du changelog.",
    "changelog_pending_admin_header": "Changelog en attente (CHANGELOG_PENDING.md) :",

    # --- user music submissions ---
    "usub_prompt_audio": "Envoie un fichier audio ou un document MP3 pour ton titre.",
    "usub_prompt_title": "Titre du morceau ?",
    "usub_prompt_artist": "Nom de l’artiste ?",
    "usub_prompt_genre": "Choisis un genre :",
    "usub_prompt_genre_other": "Écris le genre :",
    "usub_prompt_artwork": "Envoie la pochette (photo ou fichier image).",
    "usub_submitted": "✅ Envoyé pour validation : {title} — {artist}",
    "usub_quota_max_pending": "Tu as déjà 3 titres en attente de validation. Retire-en un ou attends l’admin.",
    "usub_quota_daily": "Tu peux envoyer jusqu’à 3 titres par jour. Réessaie demain.",
    "usub_bad_audio": "Impossible d’utiliser ce fichier. Envoie un MP3 ou un autre format audio.",
    "usub_audio_too_large": "Le fichier est trop volumineux (max {max_mb} Mo).",
    "usub_bad_artwork": "Envoie une photo ou une image pour la pochette.",
    "usub_title_invalid": "Le titre doit contenir de 1 à 200 caractères.",
    "usub_artist_invalid": "L’artiste doit contenir de 1 à 200 caractères.",
    "usub_genre_invalid": "Le genre doit contenir de 1 à 80 caractères.",
    "usub_session_expired": "La session d’envoi a expiré — recommence depuis le menu.",
    "usub_meta_confirm": "Ajouter ce titre à la bibliothèque ?\n🎵 {title}\n👤 {artist}",
    "usub_btn_meta_ok": "✅ C’est bon",
    "usub_btn_meta_edit": "✏️ Modifier",
    "usub_btn_use_file_cover": "🖼 Utiliser la pochette du fichier",
    "usub_not_found": "Envoi introuvable.",
    "usub_withdrawn": "Retiré — il ne sera pas examiné.",
    "usub_no_artwork": "Aucune pochette enregistrée.",
    "usub_my_header": "📋 Tes titres envoyés",
    "usub_my_empty": "Rien pour l’instant.",
    "usub_my_line": "• {title} — {artist} ({status})",
    "usub_detail": "🎵 {title}\n👤 {artist}\n🎼 {genre}\n📌 {status}",
    "usub_btn_submit": "📤 En envoyer un autre",
    "usub_btn_my_list": "📋 Mes envois",
    "usub_btn_withdraw": "🗑 Retirer",
    "usub_status_pending": "En attente de validation",
    "usub_status_approved": "Approuvé",
    "usub_status_rejected": "Refusé",
    "usub_status_withdrawn": "Retiré",
    "usub_genre_pop": "Pop",
    "usub_genre_rock": "Rock",
    "usub_genre_hiphop": "Hip-Hop",
    "usub_genre_electronic": "Électronique",
    "usub_genre_classical": "Classique",
    "usub_genre_jazz": "Jazz",
    "usub_genre_folk": "Folk",
    "usub_genre_metal": "Metal",
    "usub_genre_rnb": "R&B",
    "usub_genre_other": "Autre",
    "usub_admin_new": "🎵 Nouvel envoi de la communauté #{id}\n{title} — {artist}\nDe {user_id} {username}",
    "usub_admin_review": "Examiner",
    "usub_admin_queue_header": "Musique utilisateurs en attente ({count})",
    "usub_admin_queue_empty": "La file est vide.",
    "usub_admin_queue_line": "#{id} {title} — {artist} ({user})",
    "usub_admin_detail": "Envoi #{id}\n{title} — {artist}\nGenre : {genre}\nStatut : {status}\nUtilisateur : {user_id} ({username})",
    "usub_admin_listen": "▶️ Écouter",
    "usub_admin_artwork": "🖼 Pochette",
    "usub_admin_approve": "✅ Approuver",
    "usub_admin_reject": "❌ Refuser",
    "usub_admin_back_queue": "📋 File",
    "usub_admin_approved_ok": "Approuvé #{id} — visible dans la recherche.",
    "usub_admin_reject_prompt": "Choisis un motif ou envoie un court message :",
    "usub_admin_rejected_ok": "Refusé #{id}.",
    "usub_reject_low_quality": "Qualité insuffisante",
    "usub_reject_rights": "Droits / copyright",
    "usub_reject_metadata": "Métadonnées erronées",
    "usub_approved_user": "✅ Ton titre « {title} » a été approuvé — tout le monde peut le chercher et le télécharger.",
    "usub_approved_user_bonus": "✅ Ton titre « {title} » a été approuvé.\n+{bonus} téléchargements supplémentaires aujourd’hui ({used}/{limit}).",
    "usub_rejected_user": "Ton envoi « {title} » n’a pas été approuvé.\nMotif : {reason}",

    # --- language selection ---
    "lang_choose": "🌐 Choisis la langue du bot :",
    "lang_set": "✅ Langue réglée sur {lang_name}.",
    "lang_name_fa": "فارسی",
    "lang_name_en": "English",
    "lang_name_fr": "Français",
    "lang_name_es": "Español",
    "lang_name_ru": "Русский",
    "lang_name_it": "Italiano",
    # --- admin ops (en fallback) ---
    'cmd_mix': 'Mix hebdomadaire personnel',
    'cmd_gift': 'Offrir Premium à un ami',
    'cmd_terms': 'Conditions et remboursements',
    'cmd_paysupport': 'Aide pour un paiement',
    'cmd_payments': 'Liste des paiements Stars',
    'cmd_refund': 'Rembourser un paiement Stars',
    'menu_mix': '🎧 Mix hebdo',
    'menu_gift': '🎁 Offrir Premium',
    'help_new_features': "Nouveau :\n• Envoie une note vocale ou une vidéo et je te dis quelle est la chanson\n• /mix — un mix personnel chaque semaine\n• /gift — offre Premium à un ami\n• « Mauvaise version ? » sous chaque titre affiche d'autres versions",
    'btn_wrong_version': '🔀 Mauvaise version ?',
    'alt_searching': "Recherche d'autres versions…",
    'alt_header': 'Autres versions de « {title} ». Choisis-en une. Le premier remplacement est gratuit.',
    'alt_none': "Je n'ai pas trouvé d'autre version de ce titre.",
    'recog_working': "🎧 J'écoute…",
    'recog_found': '🎵 On dirait :\n{title} — {artist}',
    'recog_not_found': "Je n'ai reconnu aucune chanson dans cet extrait. Essaie 10 à 20 secondes avec moins de bruit de fond.",
    'recog_too_large': 'Ce fichier est trop volumineux. Envoie un extrait de moins de 20 Mo.',
    'recog_rate_limited': 'Tu as identifié beaucoup de chansons cette heure-ci. Réessaie un peu plus tard.',
    'recog_unavailable': "La reconnaissance de chansons n'est pas disponible pour le moment. Réessaie plus tard.",
    'btn_recog_download': '⬇️ Télécharger',
    'mix_status_on': "🎧 Ton mix hebdomadaire est activé. Chaque semaine, je t'enverrai des suggestions personnelles et les nouveautés des artistes que tu suis.",
    'mix_status_off': '🎧 Active le mix hebdomadaire pour recevoir, une fois par semaine, des suggestions personnelles et les nouveautés des artistes que tu suis.',
    'btn_mix_on': 'Activer le mix hebdo',
    'btn_mix_off': 'Désactiver le mix hebdo',
    'mix_enabled': '✅ Mix hebdomadaire activé. Le premier arrive.',
    'mix_disabled': 'Mix hebdomadaire désactivé.',
    'mix_header': '🎧 Ton mix hebdomadaire',
    'mix_new_releases': '🆕 Nouveautés des artistes que tu suis :',
    'btn_mix_daily': '📅 Sélection du jour',
    'btn_mix_weekly': '🗓 Mix hebdo',
    'mix_status_daily': "🎧 La sélection du jour est activée. Chaque jour, je t'envoie 5 titres selon tes téléchargements récents.",
    'mix_set_daily': '✅ Sélection du jour activée : 5 nouveaux titres chaque jour, selon tes téléchargements récents.',
    'mix_set_weekly': '✅ Mix hebdo activé : des choix perso et des nouveautés une fois par semaine.',
    'mix_header_daily': '🎧 Tes 5 titres du jour',
    'mix_feedback_like': '👍 Noté, plus de titres comme ça.',
    'mix_feedback_dislike': "👎 Noté, j'éviterai ce genre de titres.",
    'gift_intro': "🎁 Achète Premium pour un ami. Tu recevras un lien à lui envoyer, activé dès qu'il l'ouvre. Il n'a pas besoin d'avoir déjà utilisé le bot.",
    'btn_gift_menu': '🎁 Offrir Premium à un ami',
    'btn_gift_weekly': '🎁 Cadeau 7 jours — {stars}⭐',
    'btn_gift_monthly': '🎁 Cadeau 30 jours — {stars}⭐',
    'gift_bought': "🎁 Ton cadeau de {days} jours est prêt. Envoie ce lien à ton ami. Il ne fonctionne qu'une fois :\n{link}",
    'btn_gift_share': '📤 Envoyer à un ami',
    'gift_share_text': 'Un cadeau Premium pour toi sur HiiT Radio 🎁',
    'gift_invalid': "Ce lien cadeau n'est pas valide ou a été remboursé.",
    'gift_already_used': 'Ce cadeau a déjà été utilisé.',
    'gift_redeemed_buyer': "🎁 Ton cadeau vient d'être utilisé.",
    'gift_revoked_recipient': "L'acheteur a fait rembourser un cadeau Premium que tu avais activé, il a donc été retiré.",
    'payment_delayed': "Ton paiement est passé, mais la livraison a pris du retard. Elle se fera automatiquement dans l'heure. Sinon, utilise /paysupport.",
    'payment_refunded_user': "↩️ Ton paiement a été remboursé et l'achat a été retiré.",
    'premium_policy_note': "Le pass d'un jour se termine à minuit, heure de Téhéran. Conditions : /terms · Aide paiement : /paysupport",
    'terms_text': "Conditions d'achat\n\n• Les achats sont numériques et payés en Telegram Stars.\n• Le pass d'un jour ajoute des téléchargements pour la journée en cours uniquement. Ceux non utilisés prennent fin à minuit, heure de Téhéran.\n• Premium dure le nombre de jours indiqué. Un lien cadeau fonctionne une fois et s'active à l'ouverture.\n• Remboursements : envoie ta demande via /paysupport. L'administrateur examine chaque demande. Un remboursement retire l'achat, y compris un cadeau déjà utilisé.\n• Les notes vocales et vidéos envoyées pour reconnaître une chanson sont transmises à un service de reconnaissance tiers et ne sont pas conservées par ce bot.\n• Le service dépend de tiers et peut changer ou être interrompu.",
    'paysupport_intro': 'Explique dans ton prochain message ce qui ne va pas avec ton paiement.\n\nTes paiements récents :\n{payments}',
    'paysupport_none': 'Aucun enregistré.',
    'prompt_paysupport': 'Explique ce qui ne va pas avec ton paiement.',
    'paysupport_sent': "✅ Envoyé à l'administrateur. Tu recevras la réponse ici.",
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
