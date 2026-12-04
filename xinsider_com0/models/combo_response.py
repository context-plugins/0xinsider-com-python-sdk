from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .combo_detail import ComboDetail, ComboDetailDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ComboResponse(SdkBaseModel):
    object_: Literal["combo"] = Field(default="combo", alias="object")
    data: ComboDetail
    """One combo with its newest 100 fills and all-time lifecycle totals. Paid API callers receive full access."""

    meta: ResponseMeta


class ComboResponseDict(TypedDict):
    object_: Literal["combo"]
    data: ComboDetailDict
    meta: ResponseMetaDict
