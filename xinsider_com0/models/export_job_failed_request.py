from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .export_job_failed_data import ExportJobFailedData, ExportJobFailedDataDict


class ExportJobFailedRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["export_job_failed"] = Field(default="export_job_failed", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: ExportJobFailedData
    """``export_job_failed`` data: the owner's asynchronous export reached a terminal failure."""


class ExportJobFailedRequestDict(TypedDict):
    id: str
    type_: Literal["export_job_failed"]
    created_at: RFC3339DateTime
    data: ExportJobFailedDataDict
