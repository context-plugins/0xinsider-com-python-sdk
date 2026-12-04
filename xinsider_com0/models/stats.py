from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trader_stats_exact_stats import TraderStatsExactStats, TraderStatsExactStatsDict


class Stats(SdkBaseModel):
    """Sports and esports markets only since 2026-10-27 (#29830): markets_traded and win_rate come from the wallet's
    sports and esports record (pnl.in_scope), and total_volume from its stored trade days. A wallet that traded no
    sports or esports market never gets a record: markets_traded is 0 and win_rate is omitted (since 2026-10-29, #30589,
    #30657). A wallet that trades only combos has no record either: both are omitted (since 2026-10-29, #30637)."""

    markets_traded: Optional[int] = UNSET
    """Sports and esports markets the wallet traded, any status: pnl.in_scope.markets, dated by the sports_record
    data_quality group. Omitted until the record is computed. 0 for a wallet that traded no sports or esports market,
    which never gets a record: at its last completed sync Polymarket counted no market for it, or the sync read its
    Polymarket positions and found no sports or esports market; none is stored, and no Polymarket sports or esports
    board lists it; the sports_record group then carries the sync clock (since 2026-10-29, #30589; the second case since
    #30657). Omitted for a wallet that trades only combos and holds no single sports or esports market, which has no
    record (since 2026-10-29, #30637). Counted every Polymarket market before 2026-10-27."""

    win_rate: Optional[float] = UNSET
    """Won over decided sports and esports markets, 0 to 1: pnl.in_scope.win_rate truncated to four places, dated by the
    sports_record data_quality group. Omitted until the record is computed, while the wallet has no decided sports or
    esports market, for a wallet that traded no sports or esports market (#30589, #30657), and for one that trades only
    combos (#30637). Counted every Polymarket market before 2026-10-27."""

    daily_win_rate: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It counted mark-to-market days over every Polymarket market of the
    wallet (#29830). Read stats.all.win_days and stats.all.loss_days from GET /api/v1/trader/{address}/pnl, which count
    sports and esports days."""

    total_volume: Optional[float] = UNSET
    """Sports and esports USD volume, all time: the sum of every stored trade day's in-scope volume
    (trader_trade_daily_rollups.in_scope_volume_total), the profile's Volume traded. Dated by the volume data_quality
    group, which carries the trader sync clock. 0 for a synced wallet with no stored trade day. Omitted before the
    wallet's first completed sync and while any stored day's in-scope volume is not computed yet, so a partial sum is
    never served. Polymarket's full-history wallet-wide volume before 2026-10-27 (#29830)."""

    exact: Optional[TraderStatsExactStats] = UNSET
    """Additive lossless counterpart to ``total_volume``, present exactly when it is."""


class StatsDict(TypedDict):
    markets_traded: NotRequired[int]
    win_rate: NotRequired[float]
    daily_win_rate: NotRequired[float]
    total_volume: NotRequired[float]
    exact: NotRequired[TraderStatsExactStatsDict]
