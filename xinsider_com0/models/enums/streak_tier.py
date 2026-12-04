from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StreakTier(str, Enum):
    """Hot-streak tier (trailing-7d cross-sectional percentile). Omitted when there is no recent activity."""

    HOT = "hot"
    RISING = "rising"
    NEUTRAL = "neutral"
    COOLING = "cooling"
    COLD = "cold"

    __str__ = str.__str__


StreakTierOrStr: TypeAlias = Annotated[StreakTier | str, open_enum_validator(StreakTier)]
