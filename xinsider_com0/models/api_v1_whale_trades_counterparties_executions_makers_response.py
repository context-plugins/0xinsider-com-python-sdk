from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .counterparty_maker_page import CounterpartyMakerPage, CounterpartyMakerPageDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse(SdkBaseModel):
    object_: Literal["counterparty_maker_page"] = Field(default="counterparty_maker_page", alias="object")
    data: CounterpartyMakerPage
    meta: ResponseMeta


class ApiV1WhaleTradesCounterpartiesExecutionsMakersResponseDict(TypedDict):
    object_: Literal["counterparty_maker_page"]
    data: CounterpartyMakerPageDict
    meta: ResponseMetaDict
