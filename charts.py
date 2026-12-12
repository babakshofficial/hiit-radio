"""Download charts with movement: rank change, NEW / re-entry, peak and weeks on chart.

Everything is computed from ``download_history`` in rolling windows that step
back from now: window 0 is the live chart (last 24h or 7 days), window 1 the
one before it, and so on. ``previous_rank`` comes from window 1; for the weekly
chart ``peak`` and ``weeks`` look back ``HISTORY_WINDOWS`` weeks. Windows never
overlap, so nothing is counted twice, and no background job is needed.
"""

from __future__ import annotations

import logging
import time

logger = logging.getLogger(__name__)

KINDS = ("songs", "artists")
PERIODS = ("day", "week", "all")
CHART_SIZE = 50
HISTORY_WINDOWS = 12
CACHE_TTL = 600
_WINDOW = {"day": 86400, "week": 7 * 86400}
_cache: dict = {}


def _movement(rank: int, previous: int | None, charted_before: bool) -> tuple[str, int]:
    if previous is None:
        return ("back" if charted_before else "new"), 0
    if previous > rank:
        return "up", previous - rank
    if previous < rank:
        return "down", rank - previous
    return "same", 0


def _compute(db, kind: str, period: str, limit: int, now: float) -> list[dict]:
    window = _WINDOW.get(period)
    if window is None:
        rows = db.chart_window(kind, 0, now + 1, limit)
        for r in rows:
            r.update(previous_rank=None, movement=None, delta=0, peak=None, weeks=None)
        return rows

    rows = db.chart_window(kind, now - window, now + 1, limit)
    if not rows:
        return rows
    keys = {r["chart_key"] for r in rows}
    lookback = HISTORY_WINDOWS if period == "week" else 1
    # key -> ranks in earlier windows, newest first (None when not charted).
    earlier: dict[str, list] = {k: [] for k in keys}
    for n in range(1, lookback + 1):
        ranked = {
            r["chart_key"]: r["rank"]
            for r in db.chart_window(kind, now - (n + 1) * window, now - n * window, CHART_SIZE)
        }
        for k in keys:
            earlier[k].append(ranked.get(k))

    for r in rows:
        past = earlier[r["chart_key"]]
        prev = past[0]
        charted_before = any(rank is not None for rank in past[1:])
        r["previous_rank"] = prev
        r["movement"], r["delta"] = _movement(r["rank"], prev, charted_before)
        if period == "week":
            ranks = [r["rank"], *(rank for rank in past if rank is not None)]
            r["peak"] = min(ranks)
            r["weeks"] = len(ranks)
        else:
            r["peak"] = r["weeks"] = None
    return rows


def get_chart(db, kind: str = "songs", period: str = "week", limit: int = 10,
              now: float | None = None) -> list[dict]:
    """Ranked rows with ``rank``, ``previous_rank``, ``movement``, ``delta``,
    ``peak`` and ``weeks`` (the last two only for the weekly chart).

    Results are cached for ``CACHE_TTL`` seconds unless ``now`` is given.
    """
    kind = kind if kind in KINDS else "songs"
    period = period if period in PERIODS else "week"
    if now is not None:
        return _compute(db, kind, period, limit, now)
    key = (id(db), kind, period, limit)
    hit = _cache.get(key)
    current = time.time()
    if hit and current - hit[0] < CACHE_TTL:
        return [dict(r) for r in hit[1]]
    rows = _compute(db, kind, period, limit, current)
    _cache[key] = (current, rows)
    return [dict(r) for r in rows]


def movement_mark(row: dict) -> str:
    """Short marker: ▲3, ▼2, • (no change), 🆕 new, 🔁 re-entry, or '' when not tracked."""
    move = row.get("movement")
    if move == "up":
        return f"▲{row['delta']}"
    if move == "down":
        return f"▼{row['delta']}"
    if move == "same":
        return "•"
    if move == "new":
        return "🆕"
    if move == "back":
        return "🔁"
    return ""
