from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .artifact_data import ArtifactData, ArtifactDataDict
from .enums.next_action import NextActionOrStr
from .enums.status_data import StatusDataOrStr
from .whale_dataset_filters import WhaleDatasetFilters, WhaleDatasetFiltersDict


class DataWhaleDatasetJob(SdkBaseModel):
    job_id: int
    status: StatusDataOrStr
    """queued: waiting for a worker. A running job reads queued again, with error saying why, when its worker restarts
    for a deploy (the next worker claims it within seconds) or stops without handing it back (requeued within a minute
    of its 30-minute lease lapsing); it starts again from the beginning. running: the worker is streaming rows.
    reconcile_required: the upload finished but the storage completion answer was lost; the reconciler reads the object
    back within a minute, retries a failed readback an hour later, and moves the job to ready or failed, and expires_at
    bounds the wait. ready: downloadable until expires_at. failed: terminal; error says why; submit a new export.
    expired: the retention window passed; the file is retired, the download route answers 410, submit a new export.
    cancel_requested: the owner cancelled a running job (POST /api/v1/trader/{address}/export/cancel); the worker stops
    at its next safe point and the job reads cancelled. cancelled: terminal; the owner cancelled the job and no file was
    published; submit a new export. A job that has not reached ready by expires_at reads failed with error 'export
    expired before completion'. failed, cancelled and expired rows stay readable for 48 hours, then the job answers
    404."""

    format: Literal["ndjson"] = "ndjson"
    total_trades: int | None
    processed_trades: int | None
    file_size: int | None
    error: str | None
    terminal: bool
    """True when status never changes again (ready, failed, expired, cancelled). Stop polling."""

    next_action: NextActionOrStr
    """What to do next: poll the status route after poll_after_s, follow the download route, or submit a new export.
    Published beside status so a status value added later does not strand a client."""

    poll_after_s: Optional[int] = UNSET
    """Seconds to wait before polling again. Absent when terminal. 5 while queued, running or cancel_requested; 300
    while reconcile_required, the cadence that state can change at."""

    created_at: RFC3339DateTime
    started_at: RFC3339DateTime | None
    """When the worker last claimed the job; null while queued."""

    ready_at: RFC3339DateTime | None
    """When the file became downloadable. null before ready, and on jobs finalized before this field existed."""

    failed_at: RFC3339DateTime | None
    expires_at: RFC3339DateTime
    """The retention window: 24 hours from submit. A ready file downloads until this instant; a job that has not reached
    ready by it fails. A reused job (200 on submit) keeps its original window."""

    expired_at: RFC3339DateTime | None
    """When the job became expired; null until then."""

    data_as_of: RFC3339DateTime | None
    """Snapshot selection clock, null until the artifact is written; not provider completeness."""

    cancel_requested_at: RFC3339DateTime | None
    """When the owner asked to cancel the job; null otherwise. Set on every cancelled job, including one cancelled while
    queued. While status is cancel_requested this is the instant the worker was asked to stop."""

    cancelled_at: RFC3339DateTime | None
    """When the job reached cancelled; null until then."""

    attempt: int
    """Worker claims so far. A claim handed back when its worker restarts for a deploy is not counted, so attempt steps
    back by one when the job reads queued again for that reason."""

    max_attempts: int
    """The job fails when attempt reaches this."""

    artifact: Optional[ArtifactData] = UNSET
    """Present only while status is ready: the stored object's identity, so a client can check the download it
    receives."""

    filters: WhaleDatasetFilters
    """Normalized immutable request; [from, to), maximum 31 days; min_size rounded to cents like durable replay."""


class DataWhaleDatasetJobDict(TypedDict):
    job_id: int
    status: StatusDataOrStr
    format: Literal["ndjson"]
    total_trades: int | None
    processed_trades: int | None
    file_size: int | None
    error: str | None
    terminal: bool
    next_action: NextActionOrStr
    poll_after_s: NotRequired[int]
    created_at: RFC3339DateTime
    started_at: RFC3339DateTime | None
    ready_at: RFC3339DateTime | None
    failed_at: RFC3339DateTime | None
    expires_at: RFC3339DateTime
    expired_at: RFC3339DateTime | None
    data_as_of: RFC3339DateTime | None
    cancel_requested_at: RFC3339DateTime | None
    cancelled_at: RFC3339DateTime | None
    attempt: int
    max_attempts: int
    artifact: NotRequired[ArtifactDataDict]
    filters: WhaleDatasetFiltersDict
