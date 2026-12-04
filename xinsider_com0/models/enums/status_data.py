from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusData(str, Enum):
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

    QUEUED = "queued"
    RUNNING = "running"
    READY = "ready"
    FAILED = "failed"
    RECONCILE_REQUIRED = "reconcile_required"
    EXPIRED = "expired"
    CANCEL_REQUESTED = "cancel_requested"
    CANCELLED = "cancelled"

    __str__ = str.__str__


StatusDataOrStr: TypeAlias = Annotated[StatusData | str, open_enum_validator(StatusData)]
