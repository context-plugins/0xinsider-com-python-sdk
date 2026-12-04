from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActiveAll(str, Enum):
    ACTIVE = "active"
    CLOSED = "closed"
    ALL = "all"

    __str__ = str.__str__


StatusActiveAllOrStr: TypeAlias = Annotated[StatusActiveAll | str, open_enum_validator(StatusActiveAll)]
