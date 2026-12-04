from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind0XinsiderComMarketsApi(str, Enum):
    PROVIDER = "provider"
    DATABASE = "database"
    CACHE = "cache"
    COMPUTED = "computed"
    CLIENT_INPUT = "client_input"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


Kind0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Kind0XinsiderComMarketsApi | str, open_enum_validator(Kind0XinsiderComMarketsApi)
]
