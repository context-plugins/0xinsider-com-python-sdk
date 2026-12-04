from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .market_holder import MarketHolder, MarketHolderDict
from .market_holders_market import MarketHoldersMarket, MarketHoldersMarketDict
from .market_holders_scan import MarketHoldersScan, MarketHoldersScanDict
from .market_holders_totals import MarketHoldersTotals, MarketHoldersTotalsDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1MarketHoldersResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[MarketHolder]
    has_more: bool
    next_cursor: Optional[str] = UNSET
    """Absent on the last page."""

    total: int
    """Holders matching the request's ``outcome`` and ``min_grade`` filters across every page."""

    market: MarketHoldersMarket
    scan: MarketHoldersScan
    totals: MarketHoldersTotals
    """Roster totals BEFORE any ``outcome`` or ``min_grade`` filter, so a page always knows the whole market it was cut
    from."""

    meta: ResponseMeta


class ApiV1MarketHoldersResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[MarketHolderDict]
    has_more: bool
    next_cursor: NotRequired[str]
    total: int
    market: MarketHoldersMarketDict
    scan: MarketHoldersScanDict
    totals: MarketHoldersTotalsDict
    meta: ResponseMetaDict
