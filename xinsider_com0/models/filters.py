from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.min_grade import MinGradeOrStr


class Filters(SdkBaseModel):
    """The effective filter set this page ran with and next_cursor is bound to. Absent on an unfiltered walk."""

    trader: Optional[str] = UNSET
    """The trader parameter as given."""

    condition_id: Optional[str] = UNSET
    """The raw provider condition id after mkt_ is stripped."""

    min_grade: Optional[MinGradeOrStr] = UNSET
    min_size: Optional[float] = UNSET


class FiltersDict(TypedDict):
    trader: NotRequired[str]
    condition_id: NotRequired[str]
    min_grade: NotRequired[MinGradeOrStr]
    min_size: NotRequired[float]
