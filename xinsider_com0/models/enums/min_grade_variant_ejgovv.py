from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MinGradeVariantEjgovv(str, Enum):
    S = "S"
    A = "A"
    B = "B"

    __str__ = str.__str__


MinGradeVariantEjgovvOrStr: TypeAlias = Annotated[
    MinGradeVariantEjgovv | str, open_enum_validator(MinGradeVariantEjgovv)
]
