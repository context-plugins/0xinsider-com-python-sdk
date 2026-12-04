from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GradeAtTradeStatus(str, Enum):
    """graded: grade_at_trade holds the recorded grade. ungraded: the trader was recorded without a grade at that
    moment. unknown: no record covers the moment, which is every trade before 2026-09-19T23:00Z and a trade that fell
    between a grade change and its confirmation. unknown never means ungraded."""

    GRADED = "graded"
    UNGRADED = "ungraded"
    UNKNOWN = "unknown"

    __str__ = str.__str__


GradeAtTradeStatusOrStr: TypeAlias = Annotated[GradeAtTradeStatus | str, open_enum_validator(GradeAtTradeStatus)]
