from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .export_job_ready_data import ExportJobReadyData, ExportJobReadyDataDict


class ExportJobReadyRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["export_job_ready"] = Field(default="export_job_ready", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: ExportJobReadyData
    """``export_job_ready`` data: the owner's asynchronous export can be downloaded. Download authorization stays on the
    status and download routes."""


class ExportJobReadyRequestDict(TypedDict):
    id: str
    type_: Literal["export_job_ready"]
    created_at: RFC3339DateTime
    data: ExportJobReadyDataDict
