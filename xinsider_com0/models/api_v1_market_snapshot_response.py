from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market_snapshot import MarketSnapshot, MarketSnapshotDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1MarketSnapshotResponse(SdkBaseModel):
    object_: Literal["market_snapshot"] = Field(default="market_snapshot", alias="object")
    data: MarketSnapshot
    meta: ResponseMeta


class ApiV1MarketSnapshotResponseDict(TypedDict):
    object_: Literal["market_snapshot"]
    data: MarketSnapshotDict
    meta: ResponseMetaDict
