from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MinGrade0XinsiderComMarketsApi(str, Enum):
    """Requested holder-presence grade floor, S/A/B. A holder at that grade or better admits the row; other holders
    remain visible."""

    S = "S"
    A = "A"
    B = "B"

    __str__ = str.__str__


MinGrade0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    MinGrade0XinsiderComMarketsApi | str, open_enum_validator(MinGrade0XinsiderComMarketsApi)
]
