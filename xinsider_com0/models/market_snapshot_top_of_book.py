from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_market_snapshot_top_of_book import StatusMarketSnapshotTopOfBookOrStr


class MarketSnapshotTopOfBook(SdkBaseModel):
    status: StatusMarketSnapshotTopOfBookOrStr
    source: str
    best_bid: Optional[float] = UNSET
    best_ask: Optional[float] = UNSET
    spread_bps: Optional[int] = UNSET
    bid_depth_usdc: Optional[float] = UNSET
    ask_depth_usdc: Optional[float] = UNSET
    reason: Optional[str] = UNSET


class MarketSnapshotTopOfBookDict(TypedDict):
    status: StatusMarketSnapshotTopOfBookOrStr
    source: str
    best_bid: NotRequired[float]
    best_ask: NotRequired[float]
    spread_bps: NotRequired[int]
    bid_depth_usdc: NotRequired[float]
    ask_depth_usdc: NotRequired[float]
    reason: NotRequired[str]
