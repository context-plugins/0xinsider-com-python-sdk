from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.direction import DirectionOrStr
from .top_position import TopPosition, TopPositionDict


class SharpMoney(SdkBaseModel):
    """Outcome-aware flow from all tracked whale trades in the window, without a grade filter. BUY YES and SELL NO add
    net exposure; BUY NO and SELL YES subtract it. Gross buy/sell volumes count both outcomes. Top positions are
    separately graded. Direction uses unrounded net: negative is NO, otherwise YES; the zero tie-break is not
    conviction. Canonical; smart_money is a deprecated byte-identical alias."""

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
    top_positions: list[TopPosition]
    oldest_snapshot_as_of: RFC3339DateTime | None
    """Age of the oldest stored position snapshot behind top_positions: the minimum wallet sync clock over the positions
    this body publishes. The roster is a stored read rather than a live one, and graded wallets sit on different sync
    tiers, so this names how current the whole roster is; the response is no fresher than this timestamp. Null when the
    roster is empty or no published position carries a sync clock. It does not date net_flow_usd, the volumes or the
    trade counts, which come from large-trade event times."""


class SharpMoneyDict(TypedDict):
    net_flow_usd: float
    direction: DirectionOrStr
    token_id: str | None
    large_trade_count: int
    whale_trade_count: int
    buy_volume_usd: float
    sell_volume_usd: float
    top_positions: list[TopPositionDict]
    oldest_snapshot_as_of: RFC3339DateTime | None
