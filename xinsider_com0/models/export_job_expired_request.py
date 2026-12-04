from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .export_job_expired_data import ExportJobExpiredData, ExportJobExpiredDataDict


class ExportJobExpiredRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["export_job_expired"] = Field(default="export_job_expired", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: ExportJobExpiredData
    """``export_job_expired`` data: the owner's ready export passed retention."""


class ExportJobExpiredRequestDict(TypedDict):
    id: str
    type_: Literal["export_job_expired"]
    created_at: RFC3339DateTime
    data: ExportJobExpiredDataDict
