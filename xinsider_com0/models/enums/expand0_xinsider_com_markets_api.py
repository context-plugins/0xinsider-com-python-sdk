from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Expand0XinsiderComMarketsApi(str, Enum):
    TRUST = "trust"

    __str__ = str.__str__


Expand0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Expand0XinsiderComMarketsApi | str, open_enum_validator(Expand0XinsiderComMarketsApi)
]
