from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideSuspiciousTradeFlaggedData(str, Enum):
    """Outcome side the flagged fill took."""

    YES = "yes"
    NO = "no"

    __str__ = str.__str__


SideSuspiciousTradeFlaggedDataOrStr: TypeAlias = Annotated[
    SideSuspiciousTradeFlaggedData | str, open_enum_validator(SideSuspiciousTradeFlaggedData)
]
