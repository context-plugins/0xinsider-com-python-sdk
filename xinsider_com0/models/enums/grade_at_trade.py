from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GradeAtTrade(str, Enum):
    """The grade the trader held when the trade happened, from recorded grade history (recorded from 2026-09-19T23:00Z).
    Null unless grade_at_trade_status is graded. Never today's grade projected backward."""

    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


GradeAtTradeOrStr: TypeAlias = Annotated[GradeAtTrade | str, open_enum_validator(GradeAtTrade)]
