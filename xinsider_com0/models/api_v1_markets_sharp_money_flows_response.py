from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .smart_money_flow_market import SmartMoneyFlowMarket, SmartMoneyFlowMarketDict


class ApiV1MarketsSharpMoneyFlowsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[SmartMoneyFlowMarket]
    has_more: bool
    next_cursor: Optional[str] = UNSET
    total: Optional[int] = UNSET
    meta: ResponseMeta


class ApiV1MarketsSharpMoneyFlowsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[SmartMoneyFlowMarketDict]
    has_more: bool
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    meta: ResponseMetaDict
