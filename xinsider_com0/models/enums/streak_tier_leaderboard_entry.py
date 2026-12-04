from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreakTierLeaderboardEntry(str, Enum):
    """Hot-streak tier (trailing-7d cross-sectional percentile); a separate axis from the all-time grade. Omitted when
    there is no recent activity."""

    HOT = "hot"
    RISING = "rising"
    NEUTRAL = "neutral"
    COOLING = "cooling"
    COLD = "cold"

    __str__ = str.__str__


StreakTierLeaderboardEntryOrStr: TypeAlias = Annotated[
    StreakTierLeaderboardEntry | str, open_enum_validator(StreakTierLeaderboardEntry)
]
