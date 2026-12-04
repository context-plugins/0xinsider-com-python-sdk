from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Snapshot(SdkBaseModel):
    """Present only with consistency=snapshot. Dates the frozen response rows, not the provider's underlying
    observations."""

    as_of: RFC3339DateTime
    expires_at: RFC3339DateTime
    row_count: int


class SnapshotDict(TypedDict):
    as_of: RFC3339DateTime
    expires_at: RFC3339DateTime
    row_count: int
