from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WhaleDatasetContinuation(SdkBaseModel):
    path: Literal["/api/v1/events/feed/since"] = "/api/v1/events/feed/since"
    cursor: str
    """Opaque commit-safe replay cursor; replay the same condition_id and min_size."""

    from_commit_xid: str
    """Writer floor included by the replay cursor. It can precede the snapshot horizon to include arrivals after the
    finite window end."""

    condition_id: str | None
    min_size: str | None
    """Normalized USD threshold; pass it to the replay query."""

    deduplication_identity: str
    time_window_applies_to_deltas: Literal[False] = False
    delivery: str


class WhaleDatasetContinuationDict(TypedDict):
    path: Literal["/api/v1/events/feed/since"]
    cursor: str
    from_commit_xid: str
    condition_id: str | None
    min_size: str | None
    deduplication_identity: str
    time_window_applies_to_deltas: Literal[False]
    delivery: str
