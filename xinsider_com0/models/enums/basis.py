from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Basis(str, Enum):
    MIDPOINT = "midpoint"
    LAST_TRADE = "last_trade"

    __str__ = str.__str__


BasisOrStr: TypeAlias = Annotated[Basis | str, open_enum_validator(Basis)]
