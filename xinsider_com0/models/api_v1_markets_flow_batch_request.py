from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.timeframe_variant_byfwzh import TimeframeVariantByfwzh, TimeframeVariantByfwzhOrStr


class ApiV1MarketsFlowBatchRequest(SdkBaseModel):
    condition_ids: list[str]
    """Market condition IDs to resolve in input order."""

    timeframe: TimeframeVariantByfwzhOrStr = TimeframeVariantByfwzh._24H
    """Lookback window used for flow and trade-count context."""


class ApiV1MarketsFlowBatchRequestDict(TypedDict):
    condition_ids: list[str]
    timeframe: NotRequired[TimeframeVariantByfwzhOrStr]
