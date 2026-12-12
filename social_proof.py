"""Bot-wide like and download counts for the caption under a delivered track."""

from __future__ import annotations

import logging

import messages as msg
from cache_manager import content_key

logger = logging.getLogger(__name__)


def track_caption(db, title, artist) -> str | None:
    """Caption like '❤️ 12 · ⬇️ 340', counting the download being sent now.

    Returns None when there is nothing to show or the lookup fails, so a
    stats problem never blocks delivering the track.
    """
    if not title:
        return None
    try:
        likes, downloads = db.track_social_counts(
            content_key(title, artist or "", ""), title, artist or "",
        )
    except Exception:
        logger.exception("Could not count track likes/downloads")
        return None
    return msg.track_social_line(likes, downloads + 1) or None
