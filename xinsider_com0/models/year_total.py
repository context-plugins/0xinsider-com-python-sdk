from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class YearTotal(SdkBaseModel):
    year: int
    pnl: float


class YearTotalDict(TypedDict):
    year: int
    pnl: float
