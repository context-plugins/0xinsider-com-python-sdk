from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_data_quality_group import StatusDataQualityGroupOrStr


class DataQualityGroup(SdkBaseModel):
    """One group of response fields that share a writer and therefore share a clock."""

    group: str
    """Stable snake_case group name. Names are additive across releases, so match on the ones you know and ignore the
    rest."""

    owner: str
    """The table and column that write this group, named so the verdict can be audited (for example
    trader_rankings.computed_at)."""

    status: StatusDataQualityGroupOrStr
    """fresh: served, and as_of carries this group's real observation or computation clock. partial: some of the group's
    fields are served and some are missing. unknown: served, and this read has no clock for it, so no age may be
    inferred. untracked: 0xinsider does not track this group for this subject, by design. unavailable: the group could
    not be served. New values may be added; treat one you do not recognize as unknown. fresh means the group is tracked
    and clocked, not that it is inside any particular tolerance: compare as_of against your own."""

    as_of: Optional[RFC3339DateTime] = UNSET
    """When this group's values were observed or computed. Omitted whenever the read cannot measure it, and never filled
    with the serialization time, the cache time, or another group's clock."""

    reason: Optional[str] = UNSET
    """Why the status is not fresh. Omitted when it is."""


class DataQualityGroupDict(TypedDict):
    group: str
    owner: str
    status: StatusDataQualityGroupOrStr
    as_of: NotRequired[RFC3339DateTime]
    reason: NotRequired[str]
