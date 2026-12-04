from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.source_coverage import SourceCoverageOrStr
from .enums.status_live import StatusLiveOrStr


class EdgeHunterCategorySkillEdgeHunterSignal(SdkBaseModel):
    """Existing aggregate category evidence copied from the same ranked snapshot. Read its status, coverage and own
    clocks; it never changes admission or ordering and is not a predicted return."""

    status: StatusLiveOrStr
    model_version: str
    taxonomy_version: str | None
    platform: Literal["polymarket"] = "polymarket"
    scope: Literal["observed_goldsky_primary_taker_fill"] = "observed_goldsky_primary_taker_fill"
    source_coverage: SourceCoverageOrStr
    observation_started_at: RFC3339DateTime
    as_of: RFC3339DateTime
    canonical_category: str | None
    eligible_holders: int
    covered_holders: int
    backed_sharp_usd: float | None
    covered_backed_usd: float | None
    coverage_pct: float | None
    weighted_edge_mean: float | None
    weighted_holder_lower_mean: float | None
    specialist_backed_usd: float | None
    specialist_backed_usd_pct: float | None
    largest_holder_backed_usd_pct: float | None
    minimum_holder_event_count: int | None


class EdgeHunterCategorySkillEdgeHunterSignalDict(TypedDict):
    status: StatusLiveOrStr
    model_version: str
    taxonomy_version: str | None
    platform: Literal["polymarket"]
    scope: Literal["observed_goldsky_primary_taker_fill"]
    source_coverage: SourceCoverageOrStr
    observation_started_at: RFC3339DateTime
    as_of: RFC3339DateTime
    canonical_category: str | None
    eligible_holders: int
    covered_holders: int
    backed_sharp_usd: float | None
    covered_backed_usd: float | None
    coverage_pct: float | None
    weighted_edge_mean: float | None
    weighted_holder_lower_mean: float | None
    specialist_backed_usd: float | None
    specialist_backed_usd_pct: float | None
    largest_holder_backed_usd_pct: float | None
    minimum_holder_event_count: int | None
