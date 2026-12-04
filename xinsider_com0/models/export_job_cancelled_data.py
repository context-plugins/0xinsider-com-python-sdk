from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportJobCancelledData(SdkBaseModel):
    """``export_job_cancelled`` data: the owner's export stopped because its owner cancelled it."""

    job_id: int
    status: Literal["cancelled"] = "cancelled"
    format: str
    next_action: Literal["resubmit"] = "resubmit"


class ExportJobCancelledDataDict(TypedDict):
    job_id: int
    status: Literal["cancelled"]
    format: str
    next_action: Literal["resubmit"]
