from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastFillAction(str, Enum):
    BUY = "buy"
    SELL = "sell"

    __str__ = str.__str__


LastFillActionOrStr: TypeAlias = Annotated[LastFillAction | str, open_enum_validator(LastFillAction)]
