from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExactDecimalTraderStatsExact(SdkBaseModel):
    """stats.total_volume as an exact decimal: the sports and esports USD volume, the sum of every stored trade day's
    ``trader_trade_daily_rollups.in_scope_volume_total`` (#29830). Polymarket's full-history wallet-wide user volume
    before 2026-10-27."""

    value: str
    """Plain decimal text at full source precision, including a minus sign for negative values and trailing zeros when
    the source scale carries them. Parse as an arbitrary-precision decimal."""

    unit: str
    """Unit of the value, such as ``USD``, ``USD/share``, or ``shares``."""

    scale: int
    """Number of digits after the decimal point in ``value``'s source atom."""

    basis: str
    """Backend-owned source or derivation basis. Treat it as provenance, not as a display label."""


class ExactDecimalTraderStatsExactDict(TypedDict):
    value: str
    unit: str
    scale: int
    basis: str
