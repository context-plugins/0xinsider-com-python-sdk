from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMarketHoldersMarket(str, Enum):
    """A settled market's roster is whatever the provider still lists as open; it empties as holders redeem."""

    OPEN = "open"
    CLOSED = "closed"
    RESOLVED = "resolved"

    __str__ = str.__str__


StatusMarketHoldersMarketOrStr: TypeAlias = Annotated[
    StatusMarketHoldersMarket | str, open_enum_validator(StatusMarketHoldersMarket)
]
