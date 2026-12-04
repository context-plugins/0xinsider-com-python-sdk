from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel


class All(SdkBaseModel):
    current: float
    change: float
    change_pct: float
    best_day: float
    best_day_date: Optional[Date] = UNSET
    worst_day: float
    worst_day_date: Optional[Date] = UNSET
    win_days: int
    loss_days: int
    avg_day: float
    rebase_anchor: float


class AllDict(TypedDict):
    current: float
    change: float
    change_pct: float
    best_day: float
    best_day_date: NotRequired[Date]
    worst_day: float
    worst_day_date: NotRequired[Date]
    win_days: int
    loss_days: int
    avg_day: float
    rebase_anchor: float
