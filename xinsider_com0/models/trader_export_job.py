from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data0_xinsider_com_traders_api import Data0XinsiderComTradersApi, Data0XinsiderComTradersApiDict
from .response_meta import ResponseMeta, ResponseMetaDict


class TraderExportJob(SdkBaseModel):
    object_: Literal["trader_export_job"] = Field(default="trader_export_job", alias="object")
    data: Data0XinsiderComTradersApi
    meta: ResponseMeta


class TraderExportJobDict(TypedDict):
    object_: Literal["trader_export_job"]
    data: Data0XinsiderComTradersApiDict
    meta: ResponseMetaDict
