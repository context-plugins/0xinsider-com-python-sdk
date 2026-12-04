from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TraderExportPnlWatermark(SdkBaseModel):
    source: str
    coverage: str
    revision: int | None
    observed_at: RFC3339DateTime | None


class TraderExportPnlWatermarkDict(TypedDict):
    source: str
    coverage: str
    revision: int | None
    observed_at: RFC3339DateTime | None
