from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .unions.data0_xinsider_com_pick_of_the_day_api import (
    Data0XinsiderComPickOfTheDayApi,
    Data0XinsiderComPickOfTheDayApiDict,
)


class ApiV1PickOfTheDayResponse(SdkBaseModel):
    object_: Literal["pick_of_the_day"] = Field(default="pick_of_the_day", alias="object")
    data: Data0XinsiderComPickOfTheDayApi
    meta: ResponseMeta


class ApiV1PickOfTheDayResponseDict(TypedDict):
    object_: Literal["pick_of_the_day"]
    data: Data0XinsiderComPickOfTheDayApiDict
    meta: ResponseMetaDict
