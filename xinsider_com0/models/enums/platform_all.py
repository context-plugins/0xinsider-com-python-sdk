from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformAll(str, Enum):
    POLYMARKET = "polymarket"
    ALL = "all"

    __str__ = str.__str__


PlatformAllOrStr: TypeAlias = Annotated[PlatformAll | str, open_enum_validator(PlatformAll)]
