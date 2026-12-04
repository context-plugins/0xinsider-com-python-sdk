from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .combo_coverage import ComboCoverage, ComboCoverageDict
from .combo_fill import ComboFill, ComboFillDict
from .enums.sort import SortOrStr
from .enums.window import WindowOrStr
from .response_meta import ResponseMeta, ResponseMetaDict


class ComboFillsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[ComboFill]
    sort: SortOrStr
    window: WindowOrStr
    limit: int
    coverage: ComboCoverage
    has_more: bool
    """A continuation is available based on page fullness. Its next page may be empty."""

    next_cursor: Optional[str] = UNSET
    """Exclusive block_number:log_index continuation for recent ordering."""

    next_offset: Optional[int] = UNSET
    """Continuation offset for largest or payout ordering."""

    meta: ResponseMeta
    total: Optional[int] = UNSET
    """Not computed for combo fill pages; omitted."""


class ComboFillsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[ComboFillDict]
    sort: SortOrStr
    window: WindowOrStr
    limit: int
    coverage: ComboCoverageDict
    has_more: bool
    next_cursor: NotRequired[str]
    next_offset: NotRequired[int]
    meta: ResponseMetaDict
    total: NotRequired[int]
