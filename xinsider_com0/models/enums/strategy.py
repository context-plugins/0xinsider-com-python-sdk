from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Strategy(str, Enum):
    CATEGORY_FOCUSED = "category_focused"
    DIVERSIFIED = "diversified"
    HIGH_ACTIVITY = "high_activity"
    MIXED = "mixed"
    TWO_SIDED = "two_sided"
    UNCLASSIFIED = "unclassified"

    __str__ = str.__str__


StrategyOrStr: TypeAlias = Annotated[Strategy | str, open_enum_validator(Strategy)]
