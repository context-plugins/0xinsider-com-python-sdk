from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchStatus(str, Enum):
    """The provider status folded onto one vocabulary across leagues. unknown means the provider sent a value this API
    has no meaning for; provider_status keeps that value verbatim. Omitted when no live-score frame carries a status."""

    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    HALFTIME = "halftime"
    PENALTY_SHOOTOUT = "penalty_shootout"
    DELAYED = "delayed"
    SUSPENDED = "suspended"
    FINAL = "final"
    FINAL_OVERTIME = "final_overtime"
    FINAL_SHOOTOUT = "final_shootout"
    AWARDED = "awarded"
    FORFEIT = "forfeit"
    NOT_NECESSARY = "not_necessary"
    POSTPONED = "postponed"
    CANCELLED = "cancelled"
    UNKNOWN = "unknown"

    __str__ = str.__str__


MatchStatusOrStr: TypeAlias = Annotated[MatchStatus | str, open_enum_validator(MatchStatus)]
