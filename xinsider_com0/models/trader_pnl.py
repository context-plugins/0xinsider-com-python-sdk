from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .drawdown import Drawdown, DrawdownDict
from .entry import Entry, EntryDict
from .enums.series_status import SeriesStatusOrStr
from .monthly import Monthly, MonthlyDict
from .realized import Realized, RealizedDict
from .stats_trader_pnl import StatsTraderPnl, StatsTraderPnlDict
from .view0_xinsider_com_traders_api import View0XinsiderComTradersApi, View0XinsiderComTradersApiDict
from .year_total import YearTotal, YearTotalDict


class TraderPnl(SdkBaseModel):
    """A trader's sports and esports daily P&L object. ``id``, ``freshness_at``, ``series_status`` and ``realized`` are
    always present. The five sections -- ``entries``, ``stats``, ``monthly``, ``year_totals``, ``drawdown`` -- are
    present unless the request's ``sections`` parameter excluded them, so a request that sends no ``sections`` always
    carries all five. An excluded section is absent from the object, never null and never an empty array. While
    ``series_status`` is ``pending`` the sections are empty and never mean zero."""

    id: str
    """Prefixed trader ID (``trd_...``)."""

    view: Optional[View0XinsiderComTradersApi] = UNSET
    """Representation parameters applied to this body. Present only when the request sent ``from``, ``to`` or
    ``sections``; omitted otherwise, which is what keeps a no-parameter response identical to the one this route served
    before the parameters existed."""

    freshness_at: RFC3339DateTime | None
    """RFC3339 served-freshness clock: when the wallet's sports and esports record, which this series is read from, was
    last computed, or, for a wallet that traded no sports or esports market (#30589, #30657) or trades only combos
    (#30637) and so has no record, its last completed sync; null while series_status is pending. Always present, so read
    it as a value that can be null rather than a key that can be missing."""

    series_status: SeriesStatusOrStr
    """``ready`` when the series is served; an empty one is a wallet with no sports or esports day, or one that traded
    no sports or esports market (#30589, #30657) or trades only combos (#30637). ``pending`` when the wallet's sports
    and esports record does not carry the daily series yet: every section is empty, realized is null, and the empty
    sections never mean zero. Retry later."""

    realized: Realized | None
    """How the daily series adds up to the wallet's Sports P&L, full precision: dated_pnl + undated_pnl = realized_pnl.
    null while series_status is pending, and for a wallet that traded no sports or esports market or trades only combos,
    which has no record (#30589, #30657, #30637)."""

    entries: Optional[list[Entry]] = UNSET
    """Sports and esports daily P&L series (oldest-first): one point for each UTC day with realized P&L or sports and
    esports volume. Present unless the request's ``sections`` excluded it, and clipped to ``from``/``to`` when either is
    set. cumulative_profit and total_pnl are the running sum of daily_change from the start of the history, so a clipped
    slice keeps the same economic meaning; view.anchor carries the point before the window."""

    stats: Optional[StatsTraderPnl] = UNSET
    """Pre-derived period stats. Present unless the request's ``sections`` excluded it. Always the published
    all/90d/30d/7d windows over the full stored history; ``from``/``to`` never recompute them over the request's
    range."""

    monthly: Optional[list[Monthly]] = UNSET
    """Per-month P&L aggregation. Present unless the request's ``sections`` excluded it. Whole months over the full
    stored history, never clipped to ``from``/``to``, so a month is never a partial month."""

    year_totals: Optional[list[YearTotal]] = UNSET
    """Per-year P&L totals (ascending by year). Present unless the request's ``sections`` excluded it. Whole years over
    the full stored history, never clipped to ``from``/``to``."""

    drawdown: Optional[list[Drawdown]] = UNSET
    """Underwater (drawdown) series. Present unless the request's ``sections`` excluded it, and clipped to
    ``from``/``to`` when either is set. The running peak behind each point is the full-history peak, so a clipped slice
    is not rebased; view.anchor.drawdown carries the value at the point before the window."""


class TraderPnlDict(TypedDict):
    id: str
    view: NotRequired[View0XinsiderComTradersApiDict]
    freshness_at: RFC3339DateTime | None
    series_status: SeriesStatusOrStr
    realized: RealizedDict | None
    entries: NotRequired[list[EntryDict]]
    stats: NotRequired[StatsTraderPnlDict]
    monthly: NotRequired[list[MonthlyDict]]
    year_totals: NotRequired[list[YearTotalDict]]
    drawdown: NotRequired[list[DrawdownDict]]
