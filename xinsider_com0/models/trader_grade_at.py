from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.grade_trader_grade_at import GradeTraderGradeAtOrStr
from .enums.status_trader_grade_at import StatusTraderGradeAtOrStr
from .observation import Observation, ObservationDict


class TraderGradeAt(SdkBaseModel):
    id: str
    """Prefixed trader id (trd_<wallet>)."""

    address: str
    """Resolved wallet address, lowercased."""

    as_of: RFC3339DateTime
    """Requested event or decision time."""

    status: StatusTraderGradeAtOrStr
    """graded has a proven grade; ungraded is a proven null grade; unknown has no valid historical observation."""

    grade: GradeTraderGradeAtOrStr | None
    """Grade only when status is graded; null otherwise."""

    available_from: RFC3339DateTime | None
    """First proven visibility instant for this trader. Null when no observation exists. Earlier times remain
    unknown."""

    observation: Observation | None
    """Proof row when status is graded or ungraded. Null when history is unknown."""


class TraderGradeAtDict(TypedDict):
    id: str
    address: str
    as_of: RFC3339DateTime
    status: StatusTraderGradeAtOrStr
    grade: GradeTraderGradeAtOrStr | None
    available_from: RFC3339DateTime | None
    observation: ObservationDict | None
