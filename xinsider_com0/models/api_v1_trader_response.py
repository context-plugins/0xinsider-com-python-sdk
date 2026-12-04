from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .trader0_xinsider_com_traders_api import Trader0XinsiderComTradersApi, Trader0XinsiderComTradersApiDict


class ApiV1TraderResponse(SdkBaseModel):
    object_: Literal["trader"] = Field(default="trader", alias="object")
    data: Trader0XinsiderComTradersApi
    meta: ResponseMeta


class ApiV1TraderResponseDict(TypedDict):
    object_: Literal["trader"]
    data: Trader0XinsiderComTradersApiDict
    meta: ResponseMetaDict
