from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Timeframe(str, Enum):
    _1H = "1h"
    _4H = "4h"
    _24H = "24h"
    _7D = "7d"

    __str__ = str.__str__


TimeframeOrStr: TypeAlias = Annotated[Timeframe | str, open_enum_validator(Timeframe)]
