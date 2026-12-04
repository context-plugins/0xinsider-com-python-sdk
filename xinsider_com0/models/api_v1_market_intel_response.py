from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market_flow import MarketFlow, MarketFlowDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1MarketIntelResponse(SdkBaseModel):
    object_: Literal["market_intel"] = Field(default="market_intel", alias="object")
    data: MarketFlow
    meta: ResponseMeta


class ApiV1MarketIntelResponseDict(TypedDict):
    object_: Literal["market_intel"]
    data: MarketFlowDict
    meta: ResponseMetaDict
