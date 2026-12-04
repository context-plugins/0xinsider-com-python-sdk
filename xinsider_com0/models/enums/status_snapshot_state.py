from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSnapshotState(str, Enum):
    """final only for a body whose source read started at or after final_after (the UTC close of the range plus the
    whale-trade ingestion budget). rolling for a live range and for a closed range still inside that budget: such a body
    refreshes every five minutes, is rebuilt once after final_after, and is then frozen. Before 2026-09-22 a closed
    range read final from the calendar alone, even for a body built before the range ended (#16225)."""

    FINAL = "final"
    ROLLING = "rolling"

    __str__ = str.__str__


StatusSnapshotStateOrStr: TypeAlias = Annotated[StatusSnapshotState | str, open_enum_validator(StatusSnapshotState)]
