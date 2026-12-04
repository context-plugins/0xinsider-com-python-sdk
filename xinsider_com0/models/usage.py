from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data0_xinsider_com_usage_api import Data0XinsiderComUsageApi, Data0XinsiderComUsageApiDict
from .response_meta import ResponseMeta, ResponseMetaDict


class Usage(SdkBaseModel):
    object_: Literal["usage"] = Field(default="usage", alias="object")
    data: Data0XinsiderComUsageApi
    meta: ResponseMeta


class UsageDict(TypedDict):
    object_: Literal["usage"]
    data: Data0XinsiderComUsageApiDict
    meta: ResponseMetaDict
