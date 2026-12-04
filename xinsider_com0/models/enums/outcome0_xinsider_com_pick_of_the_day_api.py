from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Outcome0XinsiderComPickOfTheDayApi(str, Enum):
    """Settlement outcome of the backed side; 'pending' until the market resolves."""

    PENDING = "pending"
    WIN = "win"
    LOSS = "loss"
    VOID = "void"

    __str__ = str.__str__


Outcome0XinsiderComPickOfTheDayApiOrStr: TypeAlias = Annotated[
    Outcome0XinsiderComPickOfTheDayApi | str, open_enum_validator(Outcome0XinsiderComPickOfTheDayApi)
]
