from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.source0_xinsider_com_markets_api import Source0XinsiderComMarketsApiOrStr


class MarketHoldersScan(SdkBaseModel):
    source: Source0XinsiderComMarketsApiOrStr
    """``cached``: the shared holder snapshot, at most 180 s old at compute time. ``live``: the provider answered a
    fresh complete walk for this compute."""

    complete: bool
    """Always true on a served roster. An incomplete or unstable scan is a 503, never a partial list."""

    fetched_at: RFC3339DateTime | None
    """When the provider walk that produced the holder population finished."""

    wallet_count: int
    """Every distinct wallet the complete walk saw with open shares, graded or not. The roster lists the graded S/A/B
    subset."""


class MarketHoldersScanDict(TypedDict):
    source: Source0XinsiderComMarketsApiOrStr
    complete: bool
    fetched_at: RFC3339DateTime | None
    wallet_count: int
