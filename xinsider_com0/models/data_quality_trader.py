from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_quality_group import DataQualityGroup, DataQualityGroupDict
from .enums.status_data_quality import StatusDataQualityOrStr


class DataQualityTrader(SdkBaseModel):
    """Data age and coverage for this trader body. Always present. Its six groups are sync (traders.last_synced,
    covering last_active, synced_at and sync_status), sports_record (trader_product_scope_records.computed_at, covering
    pnl.in_scope, stats.markets_traded and stats.win_rate: unavailable until the wallet's sports and esports record is
    computed, partial while it has no decided sports or esports market; for a wallet that traded no sports or esports
    market, which never gets a record, partial with owner traders.last_synced, as of the completed sync that found none,
    stats.markets_traded 0 and pnl.in_scope and stats.win_rate omitted, since 2026-10-29, #30589, #30657; for a wallet
    that trades only combos and holds no single sports or esports market, partial with owner traders.last_synced and all
    three omitted, since 2026-10-29, #30637), ranking (trader_rankings.computed_at, covering grade, score, streak_tier,
    forecast_score and forecast_evidence), leaderboard_rank (leaderboard_rank_refresh_state.completed_at, the completion
    time of the latest fully completed global rank refresh, covering rank), volume (traders.last_synced, covering
    stats.total_volume, the sum of the trade days the sync stores: unavailable before the first completed sync and while
    a stored day's sports and esports volume is not computed) and positions (trader_position_snapshots.last_refreshed_at
    with traders.last_synced as fallback, covering pnl.unrealized, the open-position aggregate). Since 2026-10-27
    (#29830) there is no leaderboard_pnl group, and volume is dated by the sync clock instead of
    trader_usd_volume.observed_at. The positions clock is the latest successful /positions snapshot when one exists,
    otherwise the last completed trader sync. A rank or position value remains unknown or unavailable when its clock or
    value is absent. For an unknown wallet every group is unavailable. If the open-position read itself fails, positions
    is unavailable with a reason that says so, pnl.unrealized is absent, and the body is answered fresh (meta.cached
    false) and is not kept for later callers."""

    status: StatusDataQualityOrStr
    """fresh when every group is fresh, unavailable when every group is unavailable, and partial in every other case."""

    as_of: Optional[RFC3339DateTime] = UNSET
    """The oldest as_of among the groups that carry one: the age of the weakest clock this body rests on. Omitted when
    no group carries a clock."""

    field_groups: list[DataQualityGroup]
    """One entry per field group. Entries may be added in later releases, so match on group rather than on position or
    length."""


class DataQualityTraderDict(TypedDict):
    status: StatusDataQualityOrStr
    as_of: NotRequired[RFC3339DateTime]
    field_groups: list[DataQualityGroupDict]
