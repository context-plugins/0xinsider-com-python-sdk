from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .content_search_result import ContentSearchResult, ContentSearchResultDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1ContentSearchResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[ContentSearchResult]
    has_more: Literal[False] = False
    next_cursor: Optional[str] = UNSET
    """Omitted because content search is a bounded one-page result."""

    total: Optional[int] = UNSET
    """Absent because content search is a bounded relevance result and does not run a count query."""

    meta: ResponseMeta


class ApiV1ContentSearchResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[ContentSearchResultDict]
    has_more: Literal[False]
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    meta: ResponseMetaDict
