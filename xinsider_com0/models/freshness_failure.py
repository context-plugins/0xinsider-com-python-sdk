from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.data_quality_status import DataQualityStatusOrStr


class FreshnessFailure(SdkBaseModel):
    max_age_s: int
    """The caller's requested whole-response freshness ceiling in seconds."""

    actual_age_s: Optional[int] = UNSET
    """Age in seconds of the oldest stored data_quality.as_of clock, when one is available."""

    as_of: Optional[RFC3339DateTime] = UNSET
    """The oldest stored data-quality clock used to calculate actual_age_s, when one is available."""

    data_quality_status: DataQualityStatusOrStr
    """The trader body's whole-response data-quality status. Only fresh can satisfy max_age_s."""


class FreshnessFailureDict(TypedDict):
    max_age_s: int
    actual_age_s: NotRequired[int]
    as_of: NotRequired[RFC3339DateTime]
    data_quality_status: DataQualityStatusOrStr
