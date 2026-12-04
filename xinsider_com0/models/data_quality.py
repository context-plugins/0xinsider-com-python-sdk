from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_quality_group import DataQualityGroup, DataQualityGroupDict
from .enums.status0_xinsider_com_large_trades_api import Status0XinsiderComLargeTradesApiOrStr


class DataQuality(SdkBaseModel):
    """Compact data age and coverage for a response body, always present on the operations that publish it. Read status
    and as_of to decide whether to use the body at all, and field_groups to see which part is weak. Everything here
    comes from stored observation clocks, so a cached body reports the same ages a freshly computed one does:
    meta.cached and meta.cache_age_s stay the only transport-time facts and neither makes this block newer. The
    per-field audit object is still available through expand=trust; this is the default summary of the same question."""

    status: Status0XinsiderComLargeTradesApiOrStr
    """fresh when every group is fresh, unavailable when every group is unavailable, and partial in every other case."""

    as_of: Optional[RFC3339DateTime] = UNSET
    """The oldest as_of among the groups that carry one: the age of the weakest clock this body rests on. Omitted when
    no group carries a clock."""

    field_groups: list[DataQualityGroup]
    """One entry per field group. Entries may be added in later releases, so match on group rather than on position or
    length."""


class DataQualityDict(TypedDict):
    status: Status0XinsiderComLargeTradesApiOrStr
    as_of: NotRequired[RFC3339DateTime]
    field_groups: list[DataQualityGroupDict]
