from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .report_snapshot import ReportSnapshot, ReportSnapshotDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1ReportsMonthlyResponse(SdkBaseModel):
    object_: Literal["report_snapshot"] = Field(default="report_snapshot", alias="object")
    data: ReportSnapshot
    meta: ResponseMeta


class ApiV1ReportsMonthlyResponseDict(TypedDict):
    object_: Literal["report_snapshot"]
    data: ReportSnapshotDict
    meta: ResponseMetaDict
