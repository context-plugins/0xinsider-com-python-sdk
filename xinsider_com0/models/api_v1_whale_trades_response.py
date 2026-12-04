from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_quality_variant_zujkps import DataQualityVariantZujkps, DataQualityVariantZujkpsDict
from .large_trade import LargeTrade, LargeTradeDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1WhaleTradesResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[LargeTrade]
    data_quality: DataQualityVariantZujkps
    """Writer-backed age and coverage for this page; it is part of the representation and the ETag, while transport
    cache facts remain in meta."""

    has_more: bool
    next_cursor: Optional[str] = UNSET
    total: Optional[int] = UNSET
    """Total matching rows when the read model exposes a count; the key is absent when it does not."""

    meta: ResponseMeta


class ApiV1WhaleTradesResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[LargeTradeDict]
    data_quality: DataQualityVariantZujkpsDict
    has_more: bool
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    meta: ResponseMetaDict
