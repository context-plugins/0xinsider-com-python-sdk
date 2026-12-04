from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusBatchMarketFlowItem(str, Enum):
    OK = "ok"
    ERROR = "error"

    __str__ = str.__str__


StatusBatchMarketFlowItemOrStr: TypeAlias = Annotated[
    StatusBatchMarketFlowItem | str, open_enum_validator(StatusBatchMarketFlowItem)
]
