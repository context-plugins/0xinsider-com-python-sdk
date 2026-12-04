from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.source_coverage import SourceCoverageOrStr
from .enums.status_live import StatusLiveOrStr


class CategorySkillV2(SdkBaseModel):
    """Forward-only category evidence from observed Polymarket taker fills. Status is category eligibility, not a global
    letter grade or a guarantee of positive edge. Scores are probability differences. Unknown and degraded rows withhold
    scores. Coverage is partial; observation counts are not lifetime market counts."""

    status: StatusLiveOrStr
    model_version: str
    taxonomy_version: str | None
    platform: Literal["polymarket"] = "polymarket"
    scope: Literal["observed_goldsky_primary_taker_fill"] = "observed_goldsky_primary_taker_fill"
    source_coverage: SourceCoverageOrStr
    canonical_category: str
    as_of: RFC3339DateTime
    source_last_success_at: RFC3339DateTime | None
    observation_started_at: RFC3339DateTime
    latest_observation_at: RFC3339DateTime | None
    independent_event_count: int
    resolved_condition_count: int
    unresolved_observation_count: int
    edge_mean: float | None
    edge_sd: float | None
    edge_se: float | None
    edge_lower_95: float | None
    brier_event_avg: float | None


class CategorySkillV2Dict(TypedDict):
    status: StatusLiveOrStr
    model_version: str
    taxonomy_version: str | None
    platform: Literal["polymarket"]
    scope: Literal["observed_goldsky_primary_taker_fill"]
    source_coverage: SourceCoverageOrStr
    canonical_category: str
    as_of: RFC3339DateTime
    source_last_success_at: RFC3339DateTime | None
    observation_started_at: RFC3339DateTime
    latest_observation_at: RFC3339DateTime | None
    independent_event_count: int
    resolved_condition_count: int
    unresolved_observation_count: int
    edge_mean: float | None
    edge_sd: float | None
    edge_se: float | None
    edge_lower_95: float | None
    brier_event_avg: float | None
