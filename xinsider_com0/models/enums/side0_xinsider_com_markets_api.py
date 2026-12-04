from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XinsiderComMarketsApi(str, Enum):
    YES = "YES"
    NO = "NO"

    __str__ = str.__str__


Side0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Side0XinsiderComMarketsApi | str, open_enum_validator(Side0XinsiderComMarketsApi)
]
