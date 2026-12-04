from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .large_position import LargePosition, LargePositionDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1LargePositionsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[LargePosition]
    has_more: bool
    next_cursor: Optional[str] = UNSET
    """Opaque cursor for the next page; absent on the last page."""

    total: Optional[int] = UNSET
    """Total ranked rows when the read model exposes a count; may be absent."""

    meta: ResponseMeta


class ApiV1LargePositionsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[LargePositionDict]
    has_more: bool
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    meta: ResponseMetaDict
