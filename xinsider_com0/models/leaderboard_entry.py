from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.streak_tier_leaderboard_entry import StreakTierLeaderboardEntryOrStr
from .pnl_correction_leaderboard_entry import PnlCorrectionLeaderboardEntry, PnlCorrectionLeaderboardEntryDict
from .trader_pnl_in_scope_leaderboard_entry import (
    TraderPnlInScopeLeaderboardEntry,
    TraderPnlInScopeLeaderboardEntryDict,
)


class LeaderboardEntry(SdkBaseModel):
    id: str
    address: str
    username: Optional[str] = UNSET
    grade: Optional[str] = UNSET
    streak_tier: Optional[StreakTierLeaderboardEntryOrStr] = UNSET
    """Hot-streak tier (trailing-7d cross-sectional percentile); a separate axis from the all-time grade. Omitted when
    there is no recent activity."""

    score: Optional[float] = UNSET
    pnl: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was Polymarket's all-time leaderboard P&L, which covered every
    Polymarket market of the wallet, and wallet figures cover sports and esports markets only (#29971). Read
    in_scope.realized_pnl."""

    realized_pnl: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was native Polymarket realized P&L over every Polymarket market of
    the wallet, and wallet figures cover sports and esports markets only (#29971). Read in_scope.realized_pnl."""

    pnl_correction: Optional[PnlCorrectionLeaderboardEntry] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was the neg-risk conversion correction to the wallet-wide
    realized_pnl (#29971). Its sports and esports part is inside in_scope.realized_pnl."""

    volume: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was full-history USD cash volume over every Polymarket market of
    the wallet, and wallet figures cover sports and esports markets only (#29971)."""

    markets_traded: Optional[int] = UNSET
    """Sports and esports markets on the wallet's record, the same count as in_scope.markets. Since 2026-10-27 (#29971);
    before, it counted every Polymarket market. Sent exactly when in_scope is."""

    win_rate: Optional[float] = UNSET
    """The wallet's sports and esports win rate, in_scope.win_rate rounded to four places. Since 2026-10-27 (#29971);
    before, it covered every Polymarket market. ?category= decides WHICH wallets are listed (the wallet must be ranked
    in that category); it does not rescope this field. For a per-category record use GET
    /api/v1/trader/{address}/categories. Omitted when in_scope is omitted or has no win rate."""

    in_scope: Optional[TraderPnlInScopeLeaderboardEntry] = UNSET
    """Additive (#27859): the wallet's sports and esports record, the same object as GET /api/v1/trader/{address}
    pnl.in_scope, as of the leaderboard's last refresh. The 0xinsider leaderboard page shows and sorts by
    in_scope.realized_pnl and in_scope.win_rate. Omitted until 0xinsider has computed the wallet's record; absent means
    not computed yet, never zero."""

    strategy_type: Optional[str] = UNSET
    """Observed trading style identifier. New rows use two_sided, category_focused, high_activity, diversified, mixed,
    or unclassified, counted over the wallet's sports and esports markets only. Historical identifiers remain readable
    during normal reclassification; style does not predict skill or intent."""

    platform: Literal["polymarket"] = "polymarket"
    """Provider platform. Always polymarket."""

    last_active: Optional[RFC3339DateTime] = UNSET


class LeaderboardEntryDict(TypedDict):
    id: str
    address: str
    username: NotRequired[str]
    grade: NotRequired[str]
    streak_tier: NotRequired[StreakTierLeaderboardEntryOrStr]
    score: NotRequired[float]
    pnl: NotRequired[float]
    realized_pnl: NotRequired[float]
    pnl_correction: NotRequired[PnlCorrectionLeaderboardEntryDict]
    volume: NotRequired[float]
    markets_traded: NotRequired[int]
    win_rate: NotRequired[float]
    in_scope: NotRequired[TraderPnlInScopeLeaderboardEntryDict]
    strategy_type: NotRequired[str]
    platform: Literal["polymarket"]
    last_active: NotRequired[RFC3339DateTime]
