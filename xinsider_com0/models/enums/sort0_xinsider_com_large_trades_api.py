from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sort0XinsiderComLargeTradesApi(str, Enum):
    RECENT = "recent"
    MARKET_VOLUME_SHARE = "market_volume_share"

    __str__ = str.__str__


Sort0XinsiderComLargeTradesApiOrStr: TypeAlias = Annotated[
    Sort0XinsiderComLargeTradesApi | str, open_enum_validator(Sort0XinsiderComLargeTradesApi)
]
