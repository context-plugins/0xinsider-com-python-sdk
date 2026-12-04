from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .large_trade_detail import LargeTradeDetail, LargeTradeDetailDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1LargeTradesResponseGetLargeTrade(SdkBaseModel):
    object_: Literal["large_trade"] = Field(default="large_trade", alias="object")
    data: LargeTradeDetail
    meta: ResponseMeta


class ApiV1LargeTradesResponseGetLargeTradeDict(TypedDict):
    object_: Literal["large_trade"]
    data: LargeTradeDetailDict
    meta: ResponseMetaDict
