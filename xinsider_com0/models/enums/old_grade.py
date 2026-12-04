from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OldGrade(str, Enum):
    """The grade before the move. Never equal to ``new_grade``."""

    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


OldGradeOrStr: TypeAlias = Annotated[OldGrade | str, open_enum_validator(OldGrade)]
