from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Observation(SdkBaseModel):
    """Proof row when status is graded or ungraded. Null when history is unknown."""

    id: int
    """Immutable grade_forward_history observation id."""

    previous_observation_id: int | None
    """Previous immutable observation id when retained. A later grade change supersedes that observation but never
    erases it; this link does not assert why the grade changed."""

    observed_at: RFC3339DateTime
    """Lower bound: the grade writer had started the transition at this instant."""

    published_by: RFC3339DateTime
    """Upper bound: a later snapshot confirmed the observation was committed. This is not an exact commit timestamp."""

    model_version: str | None
    """Writer-proven model family, such as grading. Null when unknown."""

    model_build_sha: str | None
    """Exact writer build SHA when recorded. Null on old and non-model observations."""

    source_observed_by: RFC3339DateTime | None
    """Database-clock upper bound on when the grading pass read its cohort inputs. Not the event time or source
    freshness of every input; null when unknown."""


class ObservationDict(TypedDict):
    id: int
    previous_observation_id: int | None
    observed_at: RFC3339DateTime
    published_by: RFC3339DateTime
    model_version: str | None
    model_build_sha: str | None
    source_observed_by: RFC3339DateTime | None
