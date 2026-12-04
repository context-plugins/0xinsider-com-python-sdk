from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CategorySkillStatusCounts(SdkBaseModel):
    live: int
    insufficient: int
    stale: int
    unknown: int
    degraded: int


class CategorySkillStatusCountsDict(TypedDict):
    live: int
    insufficient: int
    stale: int
    unknown: int
    degraded: int
