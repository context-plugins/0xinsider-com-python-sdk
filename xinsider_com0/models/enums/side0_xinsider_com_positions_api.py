from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XinsiderComPositionsApi(str, Enum):
    """Binary outcome side. Non-binary positions are not surfaced on V1."""

    YES = "YES"
    NO = "NO"

    __str__ = str.__str__


Side0XinsiderComPositionsApiOrStr: TypeAlias = Annotated[
    Side0XinsiderComPositionsApi | str, open_enum_validator(Side0XinsiderComPositionsApi)
]
