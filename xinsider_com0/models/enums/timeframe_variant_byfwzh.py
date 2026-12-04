from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeframeVariantByfwzh(str, Enum):
    """Lookback window used for flow and trade-count context."""

    _1H = "1h"
    _4H = "4h"
    _24H = "24h"
    _7D = "7d"

    __str__ = str.__str__


TimeframeVariantByfwzhOrStr: TypeAlias = Annotated[
    TimeframeVariantByfwzh | str, open_enum_validator(TimeframeVariantByfwzh)
]
