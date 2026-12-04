from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .counterparty_analysis import CounterpartyAnalysis, CounterpartyAnalysisDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1LargeTradesCounterpartiesExecutionsResponse(SdkBaseModel):
    object_: Literal["counterparty_analysis"] = Field(default="counterparty_analysis", alias="object")
    data: CounterpartyAnalysis
    meta: ResponseMeta


class ApiV1LargeTradesCounterpartiesExecutionsResponseDict(TypedDict):
    object_: Literal["counterparty_analysis"]
    data: CounterpartyAnalysisDict
    meta: ResponseMetaDict
