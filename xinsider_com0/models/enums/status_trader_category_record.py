from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTraderCategoryRecord(str, Enum):
    """measured: decided cleared min_decided_for_win_rate and win_rate carries the rate. not_enough_data: the counts are
    real but the sample is under the floor, so no percent is published. A failed read is an error response, never a
    status value."""

    MEASURED = "measured"
    NOT_ENOUGH_DATA = "not_enough_data"

    __str__ = str.__str__


StatusTraderCategoryRecordOrStr: TypeAlias = Annotated[
    StatusTraderCategoryRecord | str, open_enum_validator(StatusTraderCategoryRecord)
]
