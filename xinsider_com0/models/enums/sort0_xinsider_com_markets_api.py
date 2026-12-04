from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort0XinsiderComMarketsApi(str, Enum):
    TRENDING = "trending"
    HOT = "hot"
    EXPIRING = "expiring"
    LARGE_TRADES = "large_trades"
    WHALES = "whales"
    VOLUME = "volume"
    NEWEST = "newest"

    __str__ = str.__str__


Sort0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Sort0XinsiderComMarketsApi | str, open_enum_validator(Sort0XinsiderComMarketsApi)
]
