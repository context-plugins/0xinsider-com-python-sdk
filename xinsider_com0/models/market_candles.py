from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.resolution import ResolutionOrStr
from .outcome_candles import OutcomeCandles, OutcomeCandlesDict


class MarketCandles(SdkBaseModel):
    """Provider-first bucketed OHLC price candles for a market's outcome tokens, derived from our stored copy of the
    Polymarket CLOB prices-history series (covers open and resolved markets)."""

    condition_id: str
    """Market condition id the candles were read for."""

    resolution: ResolutionOrStr
    """Bucketing granularity that produced these candles."""

    outcomes: list[OutcomeCandles]
    """One entry per present provider token (YES first, then NO); empty when no tokens have been fetched yet."""


class MarketCandlesDict(TypedDict):
    condition_id: str
    resolution: ResolutionOrStr
    outcomes: list[OutcomeCandlesDict]
