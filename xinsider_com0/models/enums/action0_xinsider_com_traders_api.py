from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action0XinsiderComTradersApi(str, Enum):
    """The wallet's own side of this fill: buy or sell."""

    BUY = "buy"
    SELL = "sell"

    __str__ = str.__str__


Action0XinsiderComTradersApiOrStr: TypeAlias = Annotated[
    Action0XinsiderComTradersApi | str, open_enum_validator(Action0XinsiderComTradersApi)
]
