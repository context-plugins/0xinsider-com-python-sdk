from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_error_body import ApiErrorBody, ApiErrorBodyDict
from .enums.status_batch_market_flow_item import StatusBatchMarketFlowItemOrStr
from .market_flow import MarketFlow, MarketFlowDict


class BatchMarketFlowItem(SdkBaseModel):
    index: int
    """Zero-based request index. Duplicate inputs keep separate result rows."""

    input: str
    status: StatusBatchMarketFlowItemOrStr
    data: Optional[MarketFlow] = UNSET
    error: Optional[ApiErrorBody] = UNSET


class BatchMarketFlowItemDict(TypedDict):
    index: int
    input: str
    status: StatusBatchMarketFlowItemOrStr
    data: NotRequired[MarketFlowDict]
    error: NotRequired[ApiErrorBodyDict]
