from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Candle(SdkBaseModel):
    """One bucketed OHLC price candle. Prices are in provider [0, 1] units, truncated to 4 decimals at the rendering
    edge."""

    t: int
    """Bucket-start unix epoch (seconds): UTC midnight for 1d, the ISO-week Monday's UTC midnight for 1w."""

    o: float
    """Open price in provider [0, 1] units (first observed point in the bucket)."""

    h: float
    """High price in provider [0, 1] units (max observed in the bucket)."""

    l_: float = Field(alias="l")
    """Low price in provider [0, 1] units (min observed in the bucket)."""

    c: float
    """Close price in provider [0, 1] units (last observed point in the bucket)."""


class CandleDict(TypedDict):
    t: int
    o: float
    h: float
    l_: float
    c: float
