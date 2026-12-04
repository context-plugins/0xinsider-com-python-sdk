from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .export_completeness import ExportCompleteness, ExportCompletenessDict
from .export_counts import ExportCounts, ExportCountsDict
from .export_source_range import ExportSourceRange, ExportSourceRangeDict
from .export_volume_reconciliation import ExportVolumeReconciliation, ExportVolumeReconciliationDict
from .large_export_policy import LargeExportPolicy, LargeExportPolicyDict


class TraderExportSnapshot(SdkBaseModel):
    address: str
    product_scope: Literal["sports_esports_v1"] = "sports_esports_v1"
    """The markets the export file's trades and markets sections hold: sports and esports markets only.
    counts.exported_markets, counts.estimated_trade_rows, counts.estimated_size_mb,
    reconciliation.exported_market_cost_basis and source_range.latest_trade_at and latest_market_activity_at describe
    those markets, and reconciliation.exported_activity_volume is the cash the wallet traded in sports and esports
    markets. source_range.first_pnl_date, last_pnl_date and pnl_series_status and counts.pnl_days describe the file's
    pnl section, the wallet's sports and esports realized P&L by day. completeness.sync_coverage is the wallet's stored
    markets (its sports and esports markets since 2026-10-27, #29366) plus the markets of other categories whose rows
    were deleted and counted (position_summary.markets_pruned on the context) and those first traded since 2026-10-26,
    which are not stored and are counted as the wallet syncs (position_summary.markets_unstored, #30165) and its combo
    markets, which Polymarket counts and no position read lists (position_summary.markets_combo, #30218), over
    Polymarket's count of every market it traded: both sides count every category, so a fully synced wallet reads 1.0
    and complete. A wallet with nothing stored and no pnl day is empty whatever its coverage."""

    generated_at: RFC3339DateTime
    source_range: ExportSourceRange
    completeness: ExportCompleteness
    reconciliation: ExportVolumeReconciliation
    counts: ExportCounts
    large_export_policy: LargeExportPolicy


class TraderExportSnapshotDict(TypedDict):
    address: str
    product_scope: Literal["sports_esports_v1"]
    generated_at: RFC3339DateTime
    source_range: ExportSourceRangeDict
    completeness: ExportCompletenessDict
    reconciliation: ExportVolumeReconciliationDict
    counts: ExportCountsDict
    large_export_policy: LargeExportPolicyDict
