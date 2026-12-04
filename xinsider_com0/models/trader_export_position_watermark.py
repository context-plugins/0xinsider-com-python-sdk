from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TraderExportPositionWatermark(SdkBaseModel):
    source: str
    coverage: str
    generation: int | None
    data_as_of: RFC3339DateTime | None


class TraderExportPositionWatermarkDict(TypedDict):
    source: str
    coverage: str
    generation: int | None
    data_as_of: RFC3339DateTime | None
