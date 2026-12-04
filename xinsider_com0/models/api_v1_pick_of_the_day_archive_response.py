from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pick_of_the_day_archive import PickOfTheDayArchive, PickOfTheDayArchiveDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1PickOfTheDayArchiveResponse(SdkBaseModel):
    object_: Literal["pick_of_the_day_archive"] = Field(default="pick_of_the_day_archive", alias="object")
    data: PickOfTheDayArchive
    meta: ResponseMeta


class ApiV1PickOfTheDayArchiveResponseDict(TypedDict):
    object_: Literal["pick_of_the_day_archive"]
    data: PickOfTheDayArchiveDict
    meta: ResponseMetaDict
