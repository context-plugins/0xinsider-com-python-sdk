from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMarketSnapshotTopOfBook(str, Enum):
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


StatusMarketSnapshotTopOfBookOrStr: TypeAlias = Annotated[
    StatusMarketSnapshotTopOfBook | str, open_enum_validator(StatusMarketSnapshotTopOfBook)
]
