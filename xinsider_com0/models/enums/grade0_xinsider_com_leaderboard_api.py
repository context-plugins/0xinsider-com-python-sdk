from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Grade0XinsiderComLeaderboardApi(str, Enum):
    """All-time trader grade; a separate axis from streak_tier. Led by realized profit on sports and esports markets
    (the money actually banked, about 95 percent of the grade; since 2026-10-22, the sports and esports share of the
    wallet's realized P&L), with forecasting calibration, risk-adjusted returns, and consistency as the tie-breaker and
    proven-trader guardrails: any grade above C requires verified net-positive realized profit on those markets, and the
    top grades also require a real track record of resolved sports and esports markets plus a survivable drawdown.
    Relative, so it drifts as the cohort moves. Omitted when the trader is Unranked (fewer than 5 markets, or too little
    verified record to cohort-rank)."""

    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


Grade0XinsiderComLeaderboardApiOrStr: TypeAlias = Annotated[
    Grade0XinsiderComLeaderboardApi | str, open_enum_validator(Grade0XinsiderComLeaderboardApi)
]
