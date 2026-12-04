from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .export_job_cancelled_data import ExportJobCancelledData, ExportJobCancelledDataDict


class ExportJobCancelledRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["export_job_cancelled"] = Field(default="export_job_cancelled", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: ExportJobCancelledData
    """``export_job_cancelled`` data: the owner's export stopped because its owner cancelled it."""


class ExportJobCancelledRequestDict(TypedDict):
    id: str
    type_: Literal["export_job_cancelled"]
    created_at: RFC3339DateTime
    data: ExportJobCancelledDataDict
