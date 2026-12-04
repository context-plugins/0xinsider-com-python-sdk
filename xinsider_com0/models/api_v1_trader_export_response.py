from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .trader_export_snapshot import TraderExportSnapshot, TraderExportSnapshotDict


class ApiV1TraderExportResponse(SdkBaseModel):
    object_: Literal["trader_export_snapshot"] = Field(default="trader_export_snapshot", alias="object")
    data: TraderExportSnapshot
    meta: ResponseMeta


class ApiV1TraderExportResponseDict(TypedDict):
    object_: Literal["trader_export_snapshot"]
    data: TraderExportSnapshotDict
    meta: ResponseMetaDict
