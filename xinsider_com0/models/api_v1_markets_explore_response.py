from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .explore_facets import ExploreFacets, ExploreFacetsDict
from .response_meta import ResponseMeta, ResponseMetaDict
from .unions.explore_entry import ExploreEntry, ExploreEntryDict


class ApiV1MarketsExploreResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[ExploreEntry]
    has_more: bool
    next_cursor: Optional[str] = UNSET
    total: Optional[int] = UNSET
    """Total matching visible entries after grouping. Present on the first page and omitted on cursor pages."""

    facets: ExploreFacets
    meta: ResponseMeta
    computed_at: Optional[RFC3339DateTime] = UNSET
    """When this response body was computed. Present whenever the body came from, or was just written to, the 60s
    explore cache. Pair it with fresh_for_seconds to derive how much longer the body may be reused: fresh_for_seconds -
    age(computed_at). Excluded from the ETag validator, so a body recomputed with identical data keeps its validator."""

    fresh_for_seconds: Optional[int] = UNSET
    """How long the body computed at computed_at is good for, in seconds. Deliberately not pre-subtracted: a cached body
    cannot carry a number that changes while it sits in the cache. Excluded from the ETag validator."""


class ApiV1MarketsExploreResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[ExploreEntryDict]
    has_more: bool
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    facets: ExploreFacetsDict
    meta: ResponseMetaDict
    computed_at: NotRequired[RFC3339DateTime]
    fresh_for_seconds: NotRequired[int]
