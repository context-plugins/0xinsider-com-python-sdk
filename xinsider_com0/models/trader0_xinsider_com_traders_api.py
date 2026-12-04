from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .category_skill_model_readiness import CategorySkillModelReadiness, CategorySkillModelReadinessDict
from .category_skill_v2 import CategorySkillV2, CategorySkillV2Dict
from .data_quality_trader import DataQualityTrader, DataQualityTraderDict
from .enums.grade import GradeOrStr
from .enums.streak_tier_leaderboard_entry import StreakTierLeaderboardEntryOrStr
from .pnl import Pnl, PnlDict
from .quant_metrics import QuantMetrics, QuantMetricsDict
from .stats import Stats, StatsDict
from .strategy0_xinsider_com_traders_api import Strategy0XinsiderComTradersApi, Strategy0XinsiderComTradersApiDict
from .trader_trust_trader import TraderTrustTrader, TraderTrustTraderDict


class Trader0XinsiderComTradersApi(SdkBaseModel):
    id: str
    """Prefixed ID (trd_...)."""

    address: str
    username: Optional[str] = UNSET
    grade: Optional[GradeOrStr] = UNSET
    streak_tier: Optional[StreakTierLeaderboardEntryOrStr] = UNSET
    """Hot-streak tier (trailing-7d cross-sectional percentile); a separate axis from the all-time grade. Omitted when
    there is no recent activity."""

    score: Optional[float] = UNSET
    forecast_score: Optional[float] = UNSET
    """Optional forecast score on the documented display scale. Null when unavailable."""

    forecast_evidence: Optional[float] = UNSET
    """Optional measured forecast context. Missing values remain unavailable rather than being inferred."""

    rank: Optional[int] = UNSET
    pnl: Pnl
    stats: Stats
    """Sports and esports markets only since 2026-10-27 (#29830): markets_traded and win_rate come from the wallet's
    sports and esports record (pnl.in_scope), and total_volume from its stored trade days. A wallet that traded no
    sports or esports market never gets a record: markets_traded is 0 and win_rate is omitted (since 2026-10-29, #30589,
    #30657). A wallet that trades only combos has no record either: both are omitted (since 2026-10-29, #30637)."""

    strategy: Optional[Strategy0XinsiderComTradersApi] = UNSET
    category_strengths: Optional[dict[str, Any]] = UNSET
    """Per-category rank context when expand=categories is requested. Values include available rank, category totals,
    performance and record counts; scaled_total_pnl is a legacy alias of total_pnl. Its measurement basis and update
    timing differ from the plain record returned by GET /api/v1/trader/{address}/categories, so the two need not agree.
    Use this for rank context and that route for the plain record. Sports and esports only (#28761): keys are sports and
    esports categories, and a category outside them is omitted, as on that route. The inner key-set is intentionally
    unconstrained and may contain additional compatibility fields."""

    quant_metrics: Optional[QuantMetrics] = UNSET
    """Deprecated since 2026-10-27 and never sent. These advanced risk and performance metrics covered every Polymarket
    market of the wallet, and wallet figures cover sports and esports markets only (#29589). expand=quant_metrics is
    still accepted and adds nothing. For the sports and esports record read pnl.in_scope here, and GET
    /api/v1/trader/{address}/pnl for its daily series. The member shape below is what the object held before; it is kept
    so existing type declarations still compile."""

    last_active: Optional[RFC3339DateTime] = UNSET
    synced_at: Optional[RFC3339DateTime] = UNSET
    sync_status: Optional[str] = UNSET
    """synced, unknown, or pending."""

    data_quality: DataQualityTrader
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

    trust: Optional[TraderTrustTrader] = UNSET
    """Field-level trust metadata. Present only when expand=trust or expand[]=trust is requested."""

    category_records: Optional[list[CategorySkillV2]] = UNSET
    """Current evidence for observed and known categories (expand=categories or expand[]=categories). Omitted unless
    expanded. Includes insufficient, stale, unknown and degraded rows; absence of a category is not proof of skill. The
    global grade is unchanged. Sports and esports only (#28827): a category outside them is omitted, as on GET
    /api/v1/trader/{address}/categories."""

    category_skill_model: Optional[CategorySkillModelReadiness] = UNSET
    """Model-wide readiness, read in the same database snapshot as category_records. Individual category rows retain
    their own status."""


class Trader0XinsiderComTradersApiDict(TypedDict):
    id: str
    address: str
    username: NotRequired[str]
    grade: NotRequired[GradeOrStr]
    streak_tier: NotRequired[StreakTierLeaderboardEntryOrStr]
    score: NotRequired[float]
    forecast_score: NotRequired[float]
    forecast_evidence: NotRequired[float]
    rank: NotRequired[int]
    pnl: PnlDict
    stats: StatsDict
    strategy: NotRequired[Strategy0XinsiderComTradersApiDict]
    category_strengths: NotRequired[dict[str, Any]]
    quant_metrics: NotRequired[QuantMetricsDict]
    last_active: NotRequired[RFC3339DateTime]
    synced_at: NotRequired[RFC3339DateTime]
    sync_status: NotRequired[str]
    data_quality: DataQualityTraderDict
    trust: NotRequired[TraderTrustTraderDict]
    category_records: NotRequired[list[CategorySkillV2Dict]]
    category_skill_model: NotRequired[CategorySkillModelReadinessDict]
