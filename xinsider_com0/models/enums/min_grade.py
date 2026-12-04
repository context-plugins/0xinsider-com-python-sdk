from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MinGrade(str, Enum):
    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


MinGradeOrStr: TypeAlias = Annotated[MinGrade | str, open_enum_validator(MinGrade)]
