from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error import Error, ErrorDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiErrorError(SdkBaseModel):
    object_: Literal["error"] = Field(default="error", alias="object")
    error: Error
    meta: ResponseMeta


class ApiErrorErrorDict(TypedDict):
    object_: Literal["error"]
    error: ErrorDict
    meta: ResponseMetaDict
