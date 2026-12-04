from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_live import StatusLiveOrStr


class CategorySkillModelReadiness(SdkBaseModel):
    """Model-wide readiness, read in the same database snapshot as category_records. Individual category rows retain
    their own status."""

    status: StatusLiveOrStr
    model_version: str
    taxonomy_version: str
    observation_started_at: RFC3339DateTime
    as_of: RFC3339DateTime
    source_last_success_at: RFC3339DateTime | None


class CategorySkillModelReadinessDict(TypedDict):
    status: StatusLiveOrStr
    model_version: str
    taxonomy_version: str
    observation_started_at: RFC3339DateTime
    as_of: RFC3339DateTime
    source_last_success_at: RFC3339DateTime | None
