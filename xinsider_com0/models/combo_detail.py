from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .combo import Combo, ComboDict
from .combo_coverage import ComboCoverage, ComboCoverageDict
from .combo_fill import ComboFill, ComboFillDict
from .combo_lifecycle_stats import ComboLifecycleStats, ComboLifecycleStatsDict


class ComboDetail(SdkBaseModel):
    """One combo with its newest 100 fills and all-time lifecycle totals. Paid API callers receive full access."""

    access: Literal["full"] = "full"
    combo: Combo
    fills: list[ComboFill]
    lifecycle: ComboLifecycleStats
    coverage: ComboCoverage


class ComboDetailDict(TypedDict):
    access: Literal["full"]
    combo: ComboDict
    fills: list[ComboFillDict]
    lifecycle: ComboLifecycleStatsDict
    coverage: ComboCoverageDict
