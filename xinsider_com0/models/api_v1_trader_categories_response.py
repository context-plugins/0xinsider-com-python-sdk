from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .trader_category_records import TraderCategoryRecords, TraderCategoryRecordsDict


class ApiV1TraderCategoriesResponse(SdkBaseModel):
    object_: Literal["trader_category_records"] = Field(default="trader_category_records", alias="object")
    data: TraderCategoryRecords
    meta: ResponseMeta


class ApiV1TraderCategoriesResponseDict(TypedDict):
    object_: Literal["trader_category_records"]
    data: TraderCategoryRecordsDict
    meta: ResponseMetaDict
