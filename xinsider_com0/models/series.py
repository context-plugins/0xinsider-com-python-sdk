from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel


class Series(SdkBaseModel):
    date: Date
    """The decided pick's publish date (YYYY-MM-DD)."""

    net_profit_usd: float
    """Running cumulative stake_usd-per-pick profit (USD) through this pick; valued losses and priced wins are booked,
    while a non-valued decided row carries profit forward unchanged."""

    hit_rate_pct: float
    """Running rolling hit rate (wins / decided * 100, to 1 decimal) through this pick."""


class SeriesDict(TypedDict):
    date: Date
    net_profit_usd: float
    hit_rate_pct: float
