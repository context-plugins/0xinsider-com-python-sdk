from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .api_discovery import ApiDiscovery, ApiDiscoveryDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1Response(SdkBaseModel):
    object_: Literal["api_discovery"] = Field(default="api_discovery", alias="object")
    data: ApiDiscovery
    meta: ResponseMeta


class ApiV1ResponseDict(TypedDict):
    object_: Literal["api_discovery"]
    data: ApiDiscoveryDict
    meta: ResponseMetaDict
