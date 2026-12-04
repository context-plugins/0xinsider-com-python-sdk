from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_response_meta import BatchResponseMeta, BatchResponseMetaDict
from .batch_trader_item import BatchTraderItem, BatchTraderItemDict


class ApiV1TradersBatchResponse(SdkBaseModel):
    object_: Literal["trader_batch"] = Field(default="trader_batch", alias="object")
    data: list[BatchTraderItem]
    meta: BatchResponseMeta


class ApiV1TradersBatchResponseDict(TypedDict):
    object_: Literal["trader_batch"]
    data: list[BatchTraderItemDict]
    meta: BatchResponseMetaDict
