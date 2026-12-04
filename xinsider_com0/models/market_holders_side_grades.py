from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MarketHoldersSideGrades(SdkBaseModel):
    s: int
    a: int
    b: int


class MarketHoldersSideGradesDict(TypedDict):
    s: int
    a: int
    b: int
