from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TraderExportCategoryWatermark(SdkBaseModel):
    source: str
    coverage: str
    publication_fence: RFC3339DateTime | None
    data_as_of: RFC3339DateTime | None


class TraderExportCategoryWatermarkDict(TypedDict):
    source: str
    coverage: str
    publication_fence: RFC3339DateTime | None
    data_as_of: RFC3339DateTime | None
