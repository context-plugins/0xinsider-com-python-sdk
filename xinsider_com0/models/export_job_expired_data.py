from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportJobExpiredData(SdkBaseModel):
    """``export_job_expired`` data: the owner's ready export passed retention."""

    job_id: int
    status: Literal["expired"] = "expired"
    format: str
    next_action: Literal["resubmit"] = "resubmit"


class ExportJobExpiredDataDict(TypedDict):
    job_id: int
    status: Literal["expired"]
    format: str
    next_action: Literal["resubmit"]
