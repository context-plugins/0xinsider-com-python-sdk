from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_market_flow_item import BatchMarketFlowItem, BatchMarketFlowItemDict
from .batch_response_meta import BatchResponseMeta, BatchResponseMetaDict


class ApiV1MarketsFlowBatchResponse(SdkBaseModel):
    object_: Literal["market_flow_batch"] = Field(default="market_flow_batch", alias="object")
    data: list[BatchMarketFlowItem]
    meta: BatchResponseMeta


class ApiV1MarketsFlowBatchResponseDict(TypedDict):
    object_: Literal["market_flow_batch"]
    data: list[BatchMarketFlowItemDict]
    meta: BatchResponseMetaDict
