from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .suspicious_trade import SuspiciousTrade, SuspiciousTradeDict


class ApiV1InsiderRadarResponseGetInsiderRadarFlag(SdkBaseModel):
    object_: Literal["radar_flag"] = Field(default="radar_flag", alias="object")
    data: SuspiciousTrade
    meta: ResponseMeta


class ApiV1InsiderRadarResponseGetInsiderRadarFlagDict(TypedDict):
    object_: Literal["radar_flag"]
    data: SuspiciousTradeDict
    meta: ResponseMetaDict
