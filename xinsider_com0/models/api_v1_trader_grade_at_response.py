from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .trader_grade_at import TraderGradeAt, TraderGradeAtDict


class ApiV1TraderGradeAtResponse(SdkBaseModel):
    object_: Literal["trader_grade_at"] = Field(default="trader_grade_at", alias="object")
    data: TraderGradeAt
    meta: ResponseMeta


class ApiV1TraderGradeAtResponseDict(TypedDict):
    object_: Literal["trader_grade_at"]
    data: TraderGradeAtDict
    meta: ResponseMetaDict
