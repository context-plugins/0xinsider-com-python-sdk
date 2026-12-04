from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportCounts(SdkBaseModel):
    pnl_days: int
    """The days in the export file's pnl section, the wallet's sports and esports realized P&L by UTC day: the file's
    export_metadata.pnl_rows, at most its earliest 3650 days. 0 while source_range.pnl_series_status is pending, and 0
    with it ready for a wallet that traded no sports or esports market."""

    exported_markets: int
    """The wallet's sports and esports markets: the rows of the export's markets section, before its 50,000-row cap."""

    estimated_trade_rows: int
    """Estimated trades in the wallet's sports and esports markets: the summed trade counts of those markets. The file
    counts its own rows in generation.source_watermarks.trades.rows."""

    estimated_size_mb: float
    """Estimated file size from estimated_trade_rows and exported_markets."""


class ExportCountsDict(TypedDict):
    pnl_days: int
    exported_markets: int
    estimated_trade_rows: int
    estimated_size_mb: float
