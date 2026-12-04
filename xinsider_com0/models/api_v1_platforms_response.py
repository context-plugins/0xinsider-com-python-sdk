from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .platforms import Platforms, PlatformsDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1PlatformsResponse(SdkBaseModel):
    object_: Literal["platforms"] = Field(default="platforms", alias="object")
    data: Platforms
    meta: ResponseMeta


class ApiV1PlatformsResponseDict(TypedDict):
    object_: Literal["platforms"]
    data: PlatformsDict
    meta: ResponseMetaDict
