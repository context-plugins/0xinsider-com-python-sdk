from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .trader_context import TraderContext, TraderContextDict


class ApiV1TraderContextResponse(SdkBaseModel):
    object_: Literal["trader_context"] = Field(default="trader_context", alias="object")
    data: TraderContext
    meta: ResponseMeta


class ApiV1TraderContextResponseDict(TypedDict):
    object_: Literal["trader_context"]
    data: TraderContextDict
    meta: ResponseMetaDict
