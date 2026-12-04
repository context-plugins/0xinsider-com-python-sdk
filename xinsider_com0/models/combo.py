from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .combo_leg import ComboLeg, ComboLegDict
from .combo_totals import ComboTotals, ComboTotalsDict
from .combo_window_stats import ComboWindowStats, ComboWindowStatsDict
from .enums.status import StatusOrStr


class Combo(SdkBaseModel):
    condition_id: str
    """Combo identifier: 0x followed by 62 lowercase hex characters. This differs from a binary market condition ID."""

    leg_count: int | None
    prepared_at: RFC3339DateTime | None
    legs_known: bool
    """Whether the preparation event has been indexed."""

    legs: list[ComboLeg]
    window: ComboWindowStats
    totals: ComboTotals
    status: StatusOrStr
    """Result of the YES conjunction, independent of the wallet side or its P&L."""

    status_reason: str | None
    """Reason the conjunction result cannot be verified, when unknown."""


class ComboDict(TypedDict):
    condition_id: str
    leg_count: int | None
    prepared_at: RFC3339DateTime | None
    legs_known: bool
    legs: list[ComboLegDict]
    window: ComboWindowStatsDict
    totals: ComboTotalsDict
    status: StatusOrStr
    status_reason: str | None
