from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status0_xinsider_com_reports_api import Status0XinsiderComReportsApiOrStr


class SnapshotCompleteness(SdkBaseModel):
    status: Status0XinsiderComReportsApiOrStr
    """complete only on a final body (snapshot.status final). partial for a live range and for a closed range whose body
    was read before final_after; reason says which. empty when the range has no whale activity."""

    reason: str
    expected_days: int
    covered_days_with_large_trade_activity: int
    """Canonical key since #16304; covered_days_with_whale_activity is its deprecated spelling, emitted beside it with
    the same value until its sunset on 2027-02-01 (#29352)."""

    covered_days_with_whale_activity: int
    """Deprecated spelling of covered_days_with_large_trade_activity, emitted beside it with the same value. Sunset
    2027-02-01 (#29352): removed from V1 on that date; read covered_days_with_large_trade_activity."""


class SnapshotCompletenessDict(TypedDict):
    status: Status0XinsiderComReportsApiOrStr
    reason: str
    expected_days: int
    covered_days_with_large_trade_activity: int
    covered_days_with_whale_activity: int
