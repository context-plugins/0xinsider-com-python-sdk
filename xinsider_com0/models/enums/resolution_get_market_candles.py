from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResolutionGetMarketCandles(str, Enum):
    _1D = "1d"
    _1W = "1w"

    __str__ = str.__str__


ResolutionGetMarketCandlesOrStr: TypeAlias = Annotated[
    ResolutionGetMarketCandles | str, open_enum_validator(ResolutionGetMarketCandles)
]
