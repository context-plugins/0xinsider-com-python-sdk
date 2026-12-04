from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_export_completeness import StatusExportCompletenessOrStr


class ExportCompleteness(SdkBaseModel):
    status: StatusExportCompletenessOrStr
    reason: str
    sync_coverage: float


class ExportCompletenessDict(TypedDict):
    status: StatusExportCompletenessOrStr
    reason: str
    sync_coverage: float
