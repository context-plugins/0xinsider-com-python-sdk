from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Platform0XinsiderComMarketsApi(str, Enum):
    POLYMARKET = "polymarket"

    __str__ = str.__str__


Platform0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Platform0XinsiderComMarketsApi | str, open_enum_validator(Platform0XinsiderComMarketsApi)
]
