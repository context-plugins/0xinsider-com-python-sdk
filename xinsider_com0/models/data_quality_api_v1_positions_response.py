from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_quality_group import DataQualityGroup, DataQualityGroupDict
from .enums.status0_xinsider_com_large_trades_api import Status0XinsiderComLargeTradesApiOrStr


class DataQualityApiV1PositionsResponse(SdkBaseModel):
    """Writer-backed age and coverage for this page; it is part of the representation and the ETag, while transport
    cache facts remain in meta."""

    status: Status0XinsiderComLargeTradesApiOrStr
    """fresh when every group is fresh, unavailable when every group is unavailable, and partial in every other case."""

    as_of: Optional[RFC3339DateTime] = UNSET
    """The oldest as_of among the groups that carry one: the age of the weakest clock this body rests on. Omitted when
    no group carries a clock."""

    field_groups: list[DataQualityGroup]
    """One entry per field group. Entries may be added in later releases, so match on group rather than on position or
    length."""


class DataQualityApiV1PositionsResponseDict(TypedDict):
    status: Status0XinsiderComLargeTradesApiOrStr
    as_of: NotRequired[RFC3339DateTime]
    field_groups: list[DataQualityGroupDict]
