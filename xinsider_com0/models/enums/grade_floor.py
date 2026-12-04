from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GradeFloor(str, Enum):
    """Minimum trader grade included in the flow."""

    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


GradeFloorOrStr: TypeAlias = Annotated[GradeFloor | str, open_enum_validator(GradeFloor)]
