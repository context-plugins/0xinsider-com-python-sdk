from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PriceStatus(str, Enum):
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


PriceStatusOrStr: TypeAlias = Annotated[PriceStatus | str, open_enum_validator(PriceStatus)]
