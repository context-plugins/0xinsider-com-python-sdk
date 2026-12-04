from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .whale_dataset_continuation import WhaleDatasetContinuation, WhaleDatasetContinuationDict
from .whale_dataset_filters import WhaleDatasetFilters, WhaleDatasetFiltersDict


class WhaleDatasetGeneration(SdkBaseModel):
    dataset_schema_version: Literal["whale_dataset_v1"] = "whale_dataset_v1"
    id: UUID
    selected_at: RFC3339DateTime
    consistency: Literal["repeatable_read_commit_horizon"] = "repeatable_read_commit_horizon"
    filters: WhaleDatasetFilters
    """Normalized immutable request; [from, to), maximum 31 days; min_size rounded to cents like durable replay."""

    commit_horizon_xid: str
    """All snapshot rows have a writer xid strictly below this closed visibility horizon. Decimal string preserves
    integer precision."""

    continuation: WhaleDatasetContinuation
    source: Literal["whale_alerts"] = "whale_alerts"
    coverage: str
    """Best-effort detected whale alerts only; not all provider fills. No trader or market enrichment."""

    expires_at: RFC3339DateTime
    extraction_elapsed_ms: int


class WhaleDatasetGenerationDict(TypedDict):
    dataset_schema_version: Literal["whale_dataset_v1"]
    id: UUID
    selected_at: RFC3339DateTime
    consistency: Literal["repeatable_read_commit_horizon"]
    filters: WhaleDatasetFiltersDict
    commit_horizon_xid: str
    continuation: WhaleDatasetContinuationDict
    source: Literal["whale_alerts"]
    coverage: str
    expires_at: RFC3339DateTime
    extraction_elapsed_ms: int
