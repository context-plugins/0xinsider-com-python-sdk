from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market_candles import MarketCandles, MarketCandlesDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1MarketCandlesResponse(SdkBaseModel):
    object_: Literal["market_candles"] = Field(default="market_candles", alias="object")
    data: MarketCandles
    """Provider-first bucketed OHLC price candles for a market's outcome tokens, derived from our stored copy of the
    Polymarket CLOB prices-history series (covers open and resolved markets)."""

    meta: ResponseMeta


class ApiV1MarketCandlesResponseDict(TypedDict):
    object_: Literal["market_candles"]
    data: MarketCandlesDict
    meta: ResponseMetaDict
