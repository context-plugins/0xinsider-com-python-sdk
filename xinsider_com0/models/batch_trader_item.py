from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_error_body0_xinsider_com_traders_api import (
    ApiErrorBody0XinsiderComTradersApi,
    ApiErrorBody0XinsiderComTradersApiDict,
)
from .enums.status_batch_trader_item import StatusBatchTraderItemOrStr
from .trader0_xinsider_com_traders_api import Trader0XinsiderComTradersApi, Trader0XinsiderComTradersApiDict


class BatchTraderItem(SdkBaseModel):
    index: int
    """Zero-based request index. Duplicate inputs keep separate result rows."""

    input: str
    status: StatusBatchTraderItemOrStr
    data: Optional[Trader0XinsiderComTradersApi] = UNSET
    error: Optional[ApiErrorBody0XinsiderComTradersApi] = UNSET


class BatchTraderItemDict(TypedDict):
    index: int
    input: str
    status: StatusBatchTraderItemOrStr
    data: NotRequired[Trader0XinsiderComTradersApiDict]
    error: NotRequired[ApiErrorBody0XinsiderComTradersApiDict]
