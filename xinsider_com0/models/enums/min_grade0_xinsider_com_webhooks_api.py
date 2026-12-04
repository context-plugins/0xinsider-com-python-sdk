from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MinGrade0XinsiderComWebhooksApi(str, Enum):
    """S is best; ungraded trades do not match."""

    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


MinGrade0XinsiderComWebhooksApiOrStr: TypeAlias = Annotated[
    MinGrade0XinsiderComWebhooksApi | str, open_enum_validator(MinGrade0XinsiderComWebhooksApi)
]
