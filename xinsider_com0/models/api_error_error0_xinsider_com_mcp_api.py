from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error_with_doc_url import ErrorWithDocUrl, ErrorWithDocUrlDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiErrorError0XinsiderComMcpApi(SdkBaseModel):
    object_: Literal["error"] = Field(default="error", alias="object")
    error: ErrorWithDocUrl
    meta: ResponseMeta


class ApiErrorError0XinsiderComMcpApiDict(TypedDict):
    object_: Literal["error"]
    error: ErrorWithDocUrlDict
    meta: ResponseMetaDict
