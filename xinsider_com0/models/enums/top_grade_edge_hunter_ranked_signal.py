from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TopGradeEdgeHunterRankedSignal(str, Enum):
    """Best grade present on the piled side; null when none."""

    S = "S"
    A = "A"
    B = "B"

    __str__ = str.__str__


TopGradeEdgeHunterRankedSignalOrStr: TypeAlias = Annotated[
    TopGradeEdgeHunterRankedSignal | str, open_enum_validator(TopGradeEdgeHunterRankedSignal)
]
