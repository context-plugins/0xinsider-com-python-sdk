from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel


class ReportSourceRange(SdkBaseModel):
    start_date: Date
    end_date: Date
    timezone: Literal["UTC"] = "UTC"


class ReportSourceRangeDict(TypedDict):
    start_date: Date
    end_date: Date
    timezone: Literal["UTC"]
