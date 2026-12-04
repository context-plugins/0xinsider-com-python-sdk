from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trust_metadata import TrustMetadata, TrustMetadataDict
from .trust_metadata_trader_trust import TrustMetadataTraderTrust, TrustMetadataTraderTrustDict
from .trust_metadata_trader_trust_variant_fgmfgx import (
    TrustMetadataTraderTrustVariantFgmfgx,
    TrustMetadataTraderTrustVariantFgmfgxDict,
)
from .trust_metadata_trader_trust_variant_hlytew import (
    TrustMetadataTraderTrustVariantHlytew,
    TrustMetadataTraderTrustVariantHlytewDict,
)
from .trust_metadata_trader_trust_variant_nmifkl import (
    TrustMetadataTraderTrustVariantNmifkl,
    TrustMetadataTraderTrustVariantNmifklDict,
)
from .trust_metadata_trader_trust_variant_qvrawz import (
    TrustMetadataTraderTrustVariantQvrawz,
    TrustMetadataTraderTrustVariantQvrawzDict,
)
from .trust_metadata_trader_trust_variant_retkza import (
    TrustMetadataTraderTrustVariantRetkza,
    TrustMetadataTraderTrustVariantRetkzaDict,
)
from .trust_metadata_trader_trust_variant_ykhbuc import (
    TrustMetadataTraderTrustVariantYkhbuc,
    TrustMetadataTraderTrustVariantYkhbucDict,
)
from .trust_metadata_variant_oybern import TrustMetadataVariantOybern, TrustMetadataVariantOybernDict


class TraderTrustTrader(SdkBaseModel):
    """Field-level trust metadata. Present only when expand=trust or expand[]=trust is requested."""

    total_pnl: TrustMetadataTraderTrustVariantNmifkl
    """Since 2026-10-27 always not_computed: pnl.total is retired and never sent (#29830). The key stays so the object
    keeps its shape."""

    realized_pnl: TrustMetadataTraderTrust
    """Since 2026-10-27 always not_computed: pnl.realized and pnl.exact are retired and never sent (#29830). The key
    stays so the object keeps its shape."""

    net_total_pnl: TrustMetadataVariantOybern
    """Since 2026-10-27 always not_computed: pnl.net_total is retired and never sent (#29830). The key stays so the
    object keeps its shape."""

    pnl_correction: Optional[TrustMetadataTraderTrustVariantYkhbuc] = UNSET
    """Deprecated since 2026-10-27 and never sent: it was present only with pnl.correction, which is retired
    (#29830)."""

    unrealized_pnl: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    markets_traded: TrustMetadataTraderTrustVariantRetkza
    """Computed, owned by trader_product_scope_records (markets) and dated by the record's computed_at, since 2026-10-27
    (#29830). For a wallet that traded no sports or esports market, which never gets a record, owned by traders
    (last_synced), the completed sync that found none, and dated by it, since 2026-10-29 (#30589, #30657; owned by
    traders (markets_traded) until #30657)."""

    win_rate: TrustMetadataTraderTrustVariantHlytew
    """Computed, owned by trader_product_scope_records (win_rate) and dated by the record's computed_at, since
    2026-10-27 (#29830)."""

    daily_win_rate: TrustMetadataTraderTrustVariantQvrawz
    """Since 2026-10-27 always not_computed: stats.daily_win_rate is retired and never sent (#29830). The key stays so
    the object keeps its shape."""

    total_volume: TrustMetadataTraderTrustVariantFgmfgx
    """Computed, owned by trader_trade_daily_rollups (in_scope_volume_total) and dated by traders.last_synced, since
    2026-10-27 (#29830)."""

    grade: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    score: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    forecast_score: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    forecast_evidence: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    rank: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    streak_tier: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    strategy: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    category_strengths: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    quant_metrics: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    last_active: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    synced_at: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    sync_status: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    category_records: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    category_skill_model: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""


class TraderTrustTraderDict(TypedDict):
    total_pnl: TrustMetadataTraderTrustVariantNmifklDict
    realized_pnl: TrustMetadataTraderTrustDict
    net_total_pnl: TrustMetadataVariantOybernDict
    pnl_correction: NotRequired[TrustMetadataTraderTrustVariantYkhbucDict]
    unrealized_pnl: TrustMetadataDict
    markets_traded: TrustMetadataTraderTrustVariantRetkzaDict
    win_rate: TrustMetadataTraderTrustVariantHlytewDict
    daily_win_rate: TrustMetadataTraderTrustVariantQvrawzDict
    total_volume: TrustMetadataTraderTrustVariantFgmfgxDict
    grade: TrustMetadataDict
    score: TrustMetadataDict
    forecast_score: TrustMetadataDict
    forecast_evidence: TrustMetadataDict
    rank: TrustMetadataDict
    streak_tier: TrustMetadataDict
    strategy: TrustMetadataDict
    category_strengths: TrustMetadataDict
    quant_metrics: TrustMetadataDict
    last_active: TrustMetadataDict
    synced_at: TrustMetadataDict
    sync_status: TrustMetadataDict
    category_records: TrustMetadataDict
    category_skill_model: TrustMetadataDict
