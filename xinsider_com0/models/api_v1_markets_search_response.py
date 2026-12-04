from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .market_search_result import MarketSearchResult, MarketSearchResultDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1MarketsSearchResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[MarketSearchResult]
    has_more: bool
    next_cursor: Optional[str] = UNSET
    total: Optional[int] = UNSET
    """Total matching rows when the read model exposes a count; the key is absent when it does not."""

    meta: ResponseMeta


class ApiV1MarketsSearchResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[MarketSearchResultDict]
    has_more: bool
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    meta: ResponseMetaDict
