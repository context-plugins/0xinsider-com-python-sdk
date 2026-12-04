from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel


class DailyPnlSeries(SdkBaseModel):
    date: Date
    pnl_usd: float


class DailyPnlSeriesDict(TypedDict):
    date: Date
    pnl_usd: float
