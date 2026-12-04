from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .combos_summary import CombosSummary, CombosSummaryDict
from .response_meta import ResponseMeta, ResponseMetaDict


class CombosSummaryResponse(SdkBaseModel):
    object_: Literal["combos_summary"] = Field(default="combos_summary", alias="object")
    data: CombosSummary
    """Stored live combo count. Null means the first count is unavailable, never zero."""

    meta: ResponseMeta


class CombosSummaryResponseDict(TypedDict):
    object_: Literal["combos_summary"]
    data: CombosSummaryDict
    meta: ResponseMetaDict
