from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .large_trade_detail import LargeTradeDetail, LargeTradeDetailDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1WhaleTradesResponseGetWhaleTrade(SdkBaseModel):
    object_: Literal["whale_trade"] = Field(default="whale_trade", alias="object")
    data: LargeTradeDetail
    meta: ResponseMeta


class ApiV1WhaleTradesResponseGetWhaleTradeDict(TypedDict):
    object_: Literal["whale_trade"]
    data: LargeTradeDetailDict
    meta: ResponseMetaDict
