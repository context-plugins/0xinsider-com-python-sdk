from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """Result of the YES conjunction, independent of the wallet side or its P&L."""

    PENDING = "pending"
    WON = "won"
    LOST = "lost"
    UNKNOWN = "unknown"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
