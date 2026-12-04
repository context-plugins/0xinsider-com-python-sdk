from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideListPositions(str, Enum):
    YES = "yes"
    NO = "no"

    __str__ = str.__str__


SideListPositionsOrStr: TypeAlias = Annotated[SideListPositions | str, open_enum_validator(SideListPositions)]
