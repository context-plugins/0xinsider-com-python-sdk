from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class Entry(SdkBaseModel):
    date: Date
    markets_traded: Optional[int] = UNSET
    """Sports and esports markets this wallet traded on this UTC day, counted from the fills 0xinsider stores for it.
    Omitted on a day whose stored fills include a market outside sports and esports (stored before October 2026), where
    the count would include it, and on a day above 20 times the wallet's median day."""

    total_volume: Optional[float] = UNSET
    """Volume in USD this wallet traded on this UTC day in sports and esports markets, buys and sells: each fill's size
    times its price, fees excluded, the measure of Polymarket user-volume ``volume_usdc``, summed from the fills
    0xinsider stores for it. A day stored before 2026-10-27 counts the cash each fill moved, fee included, until it is
    recomputed. Not Polymarket's share count, and not the full-history stats.total_volume on GET
    /api/v1/trader/{address}, which covers every market. Omitted on a day with realized P&L and no stored sports or
    esports fill, and, with markets_traded, on a day above 20 times the wallet's median day."""

    cumulative_profit: Optional[float] = UNSET
    """Running sum of daily_change through this day."""

    total_pnl: Optional[float] = UNSET
    """The same running sum as cumulative_profit."""

    daily_change: float
    """Realized P&L of the wallet's sports and esports markets dated to this UTC day: a settled market on its resolution
    day, else its last trade day; an open market's realized part on its last trade day. 0 on a day with volume and
    nothing realized."""


class EntryDict(TypedDict):
    date: Date
    markets_traded: NotRequired[int]
    total_volume: NotRequired[float]
    cumulative_profit: NotRequired[float]
    total_pnl: NotRequired[float]
    daily_change: float
