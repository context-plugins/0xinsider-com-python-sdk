from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.direction import DirectionOrStr


class SmartMoneySmartMoneyFlowMarket(SdkBaseModel):
    """Deprecated alias of sharp_money; byte-identical. Sunset 2027-02-01 (#29352): removed from V1 on that date; read
    sharp_money."""

    net_flow_usd: float
    direction: DirectionOrStr
    token_id: str | None
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the net-flow direction outcome; null when
    unavailable (e.g. unsynced markets)."""

    large_trade_count: int
    """Canonical key since #16304 (Polymarket's noun is large trade); whale_trade_count is its deprecated spelling,
    emitted beside it with the same value until its sunset on 2027-02-01 (#29352)."""

    whale_trade_count: int
    """Deprecated spelling of large_trade_count, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    removed from V1 on that date; read large_trade_count."""

    buy_volume_usd: float
    sell_volume_usd: float


class SmartMoneySmartMoneyFlowMarketDict(TypedDict):
    net_flow_usd: float
    direction: DirectionOrStr
    token_id: str | None
    large_trade_count: int
    whale_trade_count: int
    buy_volume_usd: float
    sell_volume_usd: float
