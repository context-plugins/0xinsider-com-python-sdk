from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data0_xinsider_com_system_api import Data0XinsiderComSystemApi, Data0XinsiderComSystemApiDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1HealthResponse(SdkBaseModel):
    object_: Literal["health"] = Field(default="health", alias="object")
    data: Data0XinsiderComSystemApi
    meta: ResponseMeta


class ApiV1HealthResponseDict(TypedDict):
    object_: Literal["health"]
    data: Data0XinsiderComSystemApiDict
    meta: ResponseMetaDict
