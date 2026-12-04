from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.market_scope import MarketScopeOrStr
from .top_large_trade import TopLargeTrade, TopLargeTradeDict
from .top_whale_trade import TopWhaleTrade, TopWhaleTradeDict


class ReportPayload(SdkBaseModel):
    total_large_trades: int | None
    """Canonical key since #16304; total_whale_trades is its deprecated spelling, emitted beside it with the same value
    until its sunset on 2027-02-01 (#29352)."""

    total_whale_trades: int | None
    total_large_trade_volume: float | None
    """Canonical key since #16304; total_whale_volume is its deprecated spelling, emitted beside it with the same value
    until its sunset on 2027-02-01 (#29352)."""

    total_whale_volume: float | None
    biggest_trade_size: float | None
    active_traders: int | None
    top_large_trades: list[TopLargeTrade] | None
    """Canonical key since #16304; top_whale_trades is its deprecated spelling, emitted beside it with the same value
    until its sunset on 2027-02-01 (#29352)."""

    top_whale_trades: list[TopWhaleTrade] | None
    categories: list[dict[str, Any]] | None
    grade_distribution: list[dict[str, Any]] | None
    """Counts of current grades for distinct Polymarket traders with at least one whale alert in the report's source
    date range. The grade is the current projection at snapshot materialization time, not a historical grade at trade
    time. Traders without a current ranking projection are omitted; a null grade entry means the active trader's current
    grade is unavailable."""

    market_scope: MarketScopeOrStr
    """Which markets the report counts. sports_and_esports for a period that ends on or after 2026-10-21: totals,
    categories, top trades and the grade cohort cover sports and esports markets only. all_markets for an earlier
    period, whose stored report keeps every Polymarket market it published."""


class ReportPayloadDict(TypedDict):
    total_large_trades: int | None
    total_whale_trades: int | None
    total_large_trade_volume: float | None
    total_whale_volume: float | None
    biggest_trade_size: float | None
    active_traders: int | None
    top_large_trades: list[TopLargeTradeDict] | None
    top_whale_trades: list[TopWhaleTradeDict] | None
    categories: list[dict[str, Any]] | None
    grade_distribution: list[dict[str, Any]] | None
    market_scope: MarketScopeOrStr
