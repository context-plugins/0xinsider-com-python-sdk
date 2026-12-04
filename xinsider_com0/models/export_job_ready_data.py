from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ExportJobReadyData(SdkBaseModel):
    """``export_job_ready`` data: the owner's asynchronous export can be downloaded. Download authorization stays on the
    status and download routes."""

    job_id: int
    status: Literal["ready"] = "ready"
    format: str
    next_action: Literal["download"] = "download"
    total_trades: int | None
    processed_trades: int | None
    file_size: int | None
    """Artifact size in bytes."""

    data_as_of: RFC3339DateTime | None


class ExportJobReadyDataDict(TypedDict):
    job_id: int
    status: Literal["ready"]
    format: str
    next_action: Literal["download"]
    total_trades: int | None
    processed_trades: int | None
    file_size: int | None
    data_as_of: RFC3339DateTime | None
