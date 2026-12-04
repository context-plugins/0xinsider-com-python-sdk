from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market_flow import MarketFlow, MarketFlowDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1MarketFlowResponse(SdkBaseModel):
    object_: Literal["market_flow"] = Field(default="market_flow", alias="object")
    data: MarketFlow
    meta: ResponseMeta


class ApiV1MarketFlowResponseDict(TypedDict):
    object_: Literal["market_flow"]
    data: MarketFlowDict
    meta: ResponseMetaDict
