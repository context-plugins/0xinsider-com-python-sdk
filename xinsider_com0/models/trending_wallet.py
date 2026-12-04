from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .daily_pnl_series import DailyPnlSeries, DailyPnlSeriesDict
from .enums.daily_pnl_series_status import DailyPnlSeriesStatusOrStr
from .enums.grade0_xinsider_com_leaderboard_api import Grade0XinsiderComLeaderboardApiOrStr
from .enums.streak_tier import StreakTierOrStr
from .pnl_correction_trending_wallet import PnlCorrectionTrendingWallet, PnlCorrectionTrendingWalletDict


class TrendingWallet(SdkBaseModel):
    id: str
    """Prefixed trader ID (``trd_...``)."""

    address: str
    rank: int
    """1-based rank within the full ranked set (stable across pages)."""

    username: Optional[str] = UNSET
    profile_image_url: Optional[str] = UNSET
    """Official Polymarket avatar URL (profileImage)."""

    platform: Literal["polymarket"] = "polymarket"
    """Real provider platform; surfaced, never coerced. Polymarket only."""

    trending_pnl_usd: float
    """Polymarket weekly/monthly P&L for the wallet in USD, taken from Polymarket's canonical leaderboard
    (data-api.polymarket.com/v2/leaderboard?time_period=week|month&sort_by=PNL). This is the ranking axis and the rows
    are returned in Polymarket's by-PNL order; it is the provider's number, not a locally summed realized-leaf total."""

    window_volume_usd: Optional[float] = UNSET
    """Both-sides cash volume over the window in USD, from Polymarket GET /v2/user-volume (volume_usdc). Omitted when
    Polymarket served no volume for the wallet: an absent observation, never zero. Polymarket tracks volume in whole UTC
    days, so this window is the whole-day span covering the requested one, which is not the exact span trending_pnl_usd
    was scored over."""

    window_volume_shares: Optional[float] = UNSET
    """Both-sides traded volume over the window in SHARES, from the Polymarket leaderboard row, whose own schema states
    the figure is never USD. Omitted when the row carried none."""

    window_markets_traded: int
    window_trade_days: int
    """Distinct in-window UTC trade days from our trades (0 if the winner is not in our DB)."""

    grade: Optional[Grade0XinsiderComLeaderboardApiOrStr] = UNSET
    """All-time trader grade; a separate axis from streak_tier. Led by realized profit on sports and esports markets
    (the money actually banked, about 95 percent of the grade; since 2026-10-22, the sports and esports share of the
    wallet's realized P&L), with forecasting calibration, risk-adjusted returns, and consistency as the tie-breaker and
    proven-trader guardrails: any grade above C requires verified net-positive realized profit on those markets, and the
    top grades also require a real track record of resolved sports and esports markets plus a survivable drawdown.
    Relative, so it drifts as the cohort moves. Omitted when the trader is Unranked (fewer than 5 markets, or too little
    verified record to cohort-rank)."""

    streak_tier: Optional[StreakTierOrStr] = UNSET
    """Hot-streak tier (trailing-7d cross-sectional percentile). Omitted when there is no recent activity."""

    in_scope_realized_pnl: Optional[float] = UNSET
    """Additive (#29971): the wallet's sports and esports realized P&L in USD, the same figure as
    pnl.in_scope.realized_pnl on GET /api/v1/trader/{address} and the 0xinsider profile's Sports P&L, as of the board's
    last rebuild. Context only: it does not affect the ranking, which follows trending_pnl_usd. Omitted when the wallet
    is not in the 0xinsider database or has no sports and esports record yet: absent means not computed, never zero."""

    all_time_pnl_usd: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was Polymarket's net total P&L over every Polymarket market of the
    wallet, and wallet figures cover sports and esports markets only (#29971). Read in_scope_realized_pnl."""

    pnl_correction: Optional[PnlCorrectionTrendingWallet] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was the neg-risk conversion correction to the wallet-wide
    all_time_pnl_usd (#29971). Its sports and esports part is inside in_scope_realized_pnl."""

    all_time_score: Optional[float] = UNSET
    last_synced: Optional[RFC3339DateTime] = UNSET
    daily_pnl_series: list[DailyPnlSeries]
    """The wallet's sports and esports realized P&L on each UTC day of the window, ascending, one point a day, pnl_usd 0
    on a day with none: the same in-scope realized day series the trader P&L endpoint serves. Empty while
    daily_pnl_series_status is pending, which never means zero. It leaves out non-sports markets, so it does not sum to
    trending_pnl_usd, which is Polymarket's leaderboard figure across all markets."""

    daily_pnl_series_status: DailyPnlSeriesStatusOrStr
    """``ready`` when daily_pnl_series is served; an all-zero one is a wallet with no sports or esports P&L in the
    window. ``pending`` when the wallet's sports and esports record does not carry its daily series yet, or the wallet
    is not in the 0xinsider database: daily_pnl_series is empty and never means zero. Retry later."""


class TrendingWalletDict(TypedDict):
    id: str
    address: str
    rank: int
    username: NotRequired[str]
    profile_image_url: NotRequired[str]
    platform: Literal["polymarket"]
    trending_pnl_usd: float
    window_volume_usd: NotRequired[float]
    window_volume_shares: NotRequired[float]
    window_markets_traded: int
    window_trade_days: int
    grade: NotRequired[Grade0XinsiderComLeaderboardApiOrStr]
    streak_tier: NotRequired[StreakTierOrStr]
    in_scope_realized_pnl: NotRequired[float]
    all_time_pnl_usd: NotRequired[float]
    pnl_correction: NotRequired[PnlCorrectionTrendingWalletDict]
    all_time_score: NotRequired[float]
    last_synced: NotRequired[RFC3339DateTime]
    daily_pnl_series: list[DailyPnlSeriesDict]
    daily_pnl_series_status: DailyPnlSeriesStatusOrStr
