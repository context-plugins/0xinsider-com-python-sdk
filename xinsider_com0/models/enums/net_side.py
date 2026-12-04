from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetSide(str, Enum):
    """Aggregate recent flow direction on the market; null when unavailable."""

    BUY = "BUY"
    SELL = "SELL"

    __str__ = str.__str__


NetSideOrStr: TypeAlias = Annotated[NetSide | str, open_enum_validator(NetSide)]
