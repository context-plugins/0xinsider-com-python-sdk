from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .combo_coverage_cursor import ComboCoverageCursor, ComboCoverageCursorDict
from .enums.state_combo_coverage import StateComboCoverageOrStr


class ComboCoverage(SdkBaseModel):
    state: StateComboCoverageOrStr
    ingest_enabled: bool
    cursors: list[ComboCoverageCursor]
    max_lag_blocks: int | None
    oldest_cursor_update: RFC3339DateTime | None
    lifecycle_lag_blocks: int | None
    lifecycle_backfilling: bool
    computed_at: RFC3339DateTime
    """Time the coverage state was evaluated; not a market-price timestamp."""


class ComboCoverageDict(TypedDict):
    state: StateComboCoverageOrStr
    ingest_enabled: bool
    cursors: list[ComboCoverageCursorDict]
    max_lag_blocks: int | None
    oldest_cursor_update: RFC3339DateTime | None
    lifecycle_lag_blocks: int | None
    lifecycle_backfilling: bool
    computed_at: RFC3339DateTime
