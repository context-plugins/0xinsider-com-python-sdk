from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .candle import Candle, CandleDict
from .enums.outcome import OutcomeOrStr


class OutcomeCandles(SdkBaseModel):
    """One outcome token's bucketed candle series."""

    token_id: str
    """Provider CLOB token id the candles were read for."""

    outcome: OutcomeOrStr
    """Canonical side label."""

    candles: list[Candle]
    """OHLC candles for this outcome token, ascending by bucket start."""


class OutcomeCandlesDict(TypedDict):
    token_id: str
    outcome: OutcomeOrStr
    candles: list[CandleDict]
