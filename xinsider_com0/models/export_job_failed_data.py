from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportJobFailedData(SdkBaseModel):
    """``export_job_failed`` data: the owner's asynchronous export reached a terminal failure."""

    job_id: int
    status: Literal["failed"] = "failed"
    format: str
    next_action: Literal["resubmit"] = "resubmit"
    failure_reason: str


class ExportJobFailedDataDict(TypedDict):
    job_id: int
    status: Literal["failed"]
    format: str
    next_action: Literal["resubmit"]
    failure_reason: str
