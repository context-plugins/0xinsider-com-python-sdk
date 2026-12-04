from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, RFC3339DateTime, SdkBaseModel
from .enums.pnl_series_status import PnlSeriesStatusOrStr


class ExportSourceRange(SdkBaseModel):
    first_pnl_date: Date | None
    """The first UTC day in the export file's pnl section, the wallet's sports and esports realized P&L by day: the
    file's export_metadata.pnl_date_from. Null when that section has no day, including while pnl_series_status is
    pending."""

    last_pnl_date: Date | None
    """The last UTC day in the export file's pnl section: the file's export_metadata.pnl_date_to. Null when that section
    has no day."""

    pnl_series_status: PnlSeriesStatusOrStr
    """Whether the export file's pnl section holds the wallet's sports and esports day series, the file's
    export_metadata.pnl_series_status. pending means 0xinsider has not computed the series yet: the dates are null and
    counts.pnl_days is 0, which then never means the wallet has no day. A wallet that traded no sports or esports market
    is ready with null dates and counts.pnl_days 0: it never gets a series, and with nothing stored completeness.status
    is empty (since 2026-10-29, #30620, #30657)."""

    latest_trade_at: RFC3339DateTime | None
    """The latest trade in the wallet's sports and esports markets. Null when it has none."""

    latest_market_activity_at: RFC3339DateTime | None
    """Same instant as latest_trade_at: the latest activity of the markets the export holds."""


class ExportSourceRangeDict(TypedDict):
    first_pnl_date: Date | None
    last_pnl_date: Date | None
    pnl_series_status: PnlSeriesStatusOrStr
    latest_trade_at: RFC3339DateTime | None
    latest_market_activity_at: RFC3339DateTime | None
