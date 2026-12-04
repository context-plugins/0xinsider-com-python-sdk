from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTraderEsportsGameRecord(str, Enum):
    """The same rule as the parent record: measured when decided cleared min_decided_for_win_rate, not_enough_data when
    the counts are real but the sample is under the floor. A chip on a market in this game shows this row's rate when it
    is measured and the Esports bucket's otherwise."""

    MEASURED = "measured"
    NOT_ENOUGH_DATA = "not_enough_data"

    __str__ = str.__str__


StatusTraderEsportsGameRecordOrStr: TypeAlias = Annotated[
    StatusTraderEsportsGameRecord | str, open_enum_validator(StatusTraderEsportsGameRecord)
]
