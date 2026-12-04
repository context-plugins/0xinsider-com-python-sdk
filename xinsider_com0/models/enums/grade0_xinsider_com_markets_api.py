from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Grade0XinsiderComMarketsApi(str, Enum):
    """All-time trader grade. This route lists the S/A/B cohort only, the same cohort a Pick of the Day roster lists."""

    S = "S"
    A = "A"
    B = "B"

    __str__ = str.__str__


Grade0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Grade0XinsiderComMarketsApi | str, open_enum_validator(Grade0XinsiderComMarketsApi)
]
