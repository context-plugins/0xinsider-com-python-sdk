from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Liquidity(SdkBaseModel):
    source: str
    volume_usd: float | None
    """Polymarket's traded-volume figure for the market, as last stored: cumulative taker volume in shares, each counted
    at its $1 settlement value, not the cash that changed hands (100 shares bought at $0.40 add 100, not 40). It can lag
    Polymarket's current figure. The name ends in _usd because Polymarket prints this figure with a dollar sign; it is a
    share count. Null when unavailable."""

    liquidity_usd: float | None
    volume_24h_usd: float | None
    """Polymarket's taker volume over the 24 hours before volume_24h_as_of, in shares, each counted at its $1 settlement
    value, not the cash that changed hands (100 shares bought at $0.40 add 100, not 40). The name ends in _usd because
    Polymarket prints volume with a dollar sign; it is a share count. Null when Polymarket does not report one: it omits
    the figure on closed markets and on open markets with no trades in the last 24 hours."""

    volume_24h_as_of: RFC3339DateTime | None
    """When 0xinsider read volume_24h_usd from Polymarket; the figure covers the 24 hours before this time. Null exactly
    when volume_24h_usd is null."""

    last_price: float | None
    """Always null. Polymarket snapshot prices come from outcome top-of-book midpoints."""


class LiquidityDict(TypedDict):
    source: str
    volume_usd: float | None
    liquidity_usd: float | None
    volume_24h_usd: float | None
    volume_24h_as_of: RFC3339DateTime | None
    last_price: float | None
