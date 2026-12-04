from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewGrade(str, Enum):
    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


NewGradeOrStr: TypeAlias = Annotated[NewGrade | str, open_enum_validator(NewGrade)]
