from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusBatchTraderItem(str, Enum):
    OK = "ok"
    ERROR = "error"

    __str__ = str.__str__


StatusBatchTraderItemOrStr: TypeAlias = Annotated[
    StatusBatchTraderItem | str, open_enum_validator(StatusBatchTraderItem)
]
