from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel


class TraderExportTradeWatermark(SdkBaseModel):
    source: str
    coverage: str
    """sports_esports_rows: the file holds every stored trade in the wallet's sports and esports markets.
    all_matching_rows on a file written before 2026-10-22, which holds every market's trades."""

    rows: int
    """Trade rows the file holds, counted in the same read snapshot as the rows."""

    first_activity_date: Date | None


class TraderExportTradeWatermarkDict(TypedDict):
    source: str
    coverage: str
    rows: int
    first_activity_date: Date | None
