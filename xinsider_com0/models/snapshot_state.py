from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, RFC3339DateTime, SdkBaseModel
from .enums.status_snapshot_state import StatusSnapshotStateOrStr
from .enums.storage import StorageOrStr


class SnapshotState(SdkBaseModel):
    version: int
    """Immutable content version for a durable report identity; 0 for an ephemeral explicit weekly from/to range."""

    storage: StorageOrStr
    """durable for canonical daily, ISO-week, and monthly snapshot identities; ephemeral for explicit weekly from/to
    ranges, which are recomputed within a bounded 31-day window and never persisted."""

    status: StatusSnapshotStateOrStr
    """final only for a body whose source read started at or after final_after (the UTC close of the range plus the
    whale-trade ingestion budget). rolling for a live range and for a closed range still inside that budget: such a body
    refreshes every five minutes, is rebuilt once after final_after, and is then frozen. Before 2026-09-22 a closed
    range read final from the calendar alone, even for a body built before the range ended (#16225)."""

    generated_at: RFC3339DateTime
    mutable_until: Date | None
    """For a rolling body, the UTC date on which a final body can first be built (the date of final_after); null once
    final."""

    period_closed: bool
    """Whether the source range has ended on the UTC calendar. Closing is not finality: a closed range is rolling until
    final_after."""

    final_after: RFC3339DateTime
    """The instant a source read must start at or after to produce a final body: the range's UTC close plus 7,530 s, the
    whale-trade ingestion budget (p95 block lag gate plus the projection retry budget)."""

    source_read_started_at: RFC3339DateTime | None
    """When this body's source read started, the clock finality is judged on. null for a body stored before that clock
    was recorded."""


class SnapshotStateDict(TypedDict):
    version: int
    storage: StorageOrStr
    status: StatusSnapshotStateOrStr
    generated_at: RFC3339DateTime
    mutable_until: Date | None
    period_closed: bool
    final_after: RFC3339DateTime
    source_read_started_at: RFC3339DateTime | None
