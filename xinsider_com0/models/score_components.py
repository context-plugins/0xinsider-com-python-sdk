from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScoreComponents(SdkBaseModel):
    volume_signal: float | None
    large_trade_signal: float | None
    """Canonical key since #16304; whale_signal is its deprecated spelling, emitted beside it with the same value until
    its sunset on 2027-02-01 (#29352)."""

    whale_signal: float | None
    """Deprecated spelling of large_trade_signal, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    removed from V1 on that date; read large_trade_signal."""

    liquidity_signal: float | None
    recency_signal: float | None
    sharp_money_signal: float | None
    """Canonical key since #16308; smart_money_signal is its deprecated spelling, emitted beside it with the same value
    until its sunset on 2027-02-01 (#29352)."""

    smart_money_signal: float | None
    """Deprecated spelling of sharp_money_signal; emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    removed from V1 on that date; read sharp_money_signal."""

    price_move_signal: float | None
    missing_price_penalty: float


class ScoreComponentsDict(TypedDict):
    volume_signal: float | None
    large_trade_signal: float | None
    whale_signal: float | None
    liquidity_signal: float | None
    recency_signal: float | None
    sharp_money_signal: float | None
    smart_money_signal: float | None
    price_move_signal: float | None
    missing_price_penalty: float
