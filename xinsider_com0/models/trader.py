from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.grade_at_trade import GradeAtTradeOrStr
from .enums.grade_at_trade_status import GradeAtTradeStatusOrStr


class Trader(SdkBaseModel):
    id: str
    address: str
    username: Optional[str] = UNSET
    grade: Optional[str] = UNSET
    """The trader's grade today, on every row however old. For what the grade was when the trade happened, read
    grade_at_trade."""

    grade_at_trade: GradeAtTradeOrStr | None
    """The grade the trader held when the trade happened, from recorded grade history (recorded from 2026-09-19T23:00Z).
    Null unless grade_at_trade_status is graded. Never today's grade projected backward."""

    grade_at_trade_status: GradeAtTradeStatusOrStr
    """graded: grade_at_trade holds the recorded grade. ungraded: the trader was recorded without a grade at that
    moment. unknown: no record covers the moment, which is every trade before 2026-09-19T23:00Z and a trade that fell
    between a grade change and its confirmation. unknown never means ungraded."""


class TraderDict(TypedDict):
    id: str
    address: str
    username: NotRequired[str]
    grade: NotRequired[str]
    grade_at_trade: GradeAtTradeOrStr | None
    grade_at_trade_status: GradeAtTradeStatusOrStr
