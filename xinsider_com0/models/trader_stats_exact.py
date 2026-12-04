from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .exact_decimal_trader_stats_exact import ExactDecimalTraderStatsExact, ExactDecimalTraderStatsExactDict


class TraderStatsExact(SdkBaseModel):
    """Lossless counterparts for trader statistics. The object is present exactly when stats.total_volume is."""

    total_volume: ExactDecimalTraderStatsExact
    """stats.total_volume as an exact decimal: the sports and esports USD volume, the sum of every stored trade day's
    ``trader_trade_daily_rollups.in_scope_volume_total`` (#29830). Polymarket's full-history wallet-wide user volume
    before 2026-10-27."""


class TraderStatsExactDict(TypedDict):
    total_volume: ExactDecimalTraderStatsExactDict
