from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpandGetEventReplaySince(str, Enum):
    TRADE = "trade"

    __str__ = str.__str__


ExpandGetEventReplaySinceOrStr: TypeAlias = Annotated[
    ExpandGetEventReplaySince | str, open_enum_validator(ExpandGetEventReplaySince)
]
