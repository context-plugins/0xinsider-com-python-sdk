from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GradeTraderGradeAt(str, Enum):
    """Grade only when status is graded; null otherwise."""

    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


GradeTraderGradeAtOrStr: TypeAlias = Annotated[GradeTraderGradeAt | str, open_enum_validator(GradeTraderGradeAt)]
