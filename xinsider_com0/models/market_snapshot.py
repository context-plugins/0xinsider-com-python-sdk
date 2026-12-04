from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .freshness_market_snapshot import FreshnessMarketSnapshot, FreshnessMarketSnapshotDict
from .liquidity import Liquidity, LiquidityDict
from .market_market_snapshot import MarketMarketSnapshot, MarketMarketSnapshotDict
from .market_snapshot_trust_market_snapshot import (
    MarketSnapshotTrustMarketSnapshot,
    MarketSnapshotTrustMarketSnapshotDict,
)
from .outcome_market_snapshot import OutcomeMarketSnapshot, OutcomeMarketSnapshotDict
from .sports import Sports, SportsDict


class MarketSnapshot(SdkBaseModel):
    market: MarketMarketSnapshot
    outcomes: list[OutcomeMarketSnapshot]
    liquidity: Liquidity
    sports: Sports
    freshness: FreshnessMarketSnapshot
    trust: Optional[MarketSnapshotTrustMarketSnapshot] = UNSET
    """Price and spread trust metadata. Present only when expand=trust or expand[]=trust is requested."""


class MarketSnapshotDict(TypedDict):
    market: MarketMarketSnapshotDict
    outcomes: list[OutcomeMarketSnapshotDict]
    liquidity: LiquidityDict
    sports: SportsDict
    freshness: FreshnessMarketSnapshotDict
    trust: NotRequired[MarketSnapshotTrustMarketSnapshotDict]
