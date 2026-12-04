from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .completeness0_xinsider_com_large_trades_api import (
    Completeness0XinsiderComLargeTradesApi,
    Completeness0XinsiderComLargeTradesApiDict,
)
from .source0_xinsider_com_large_trades_api import (
    Source0XinsiderComLargeTradesApi,
    Source0XinsiderComLargeTradesApiDict,
)


class LargeTradeHistoryMeta(SdkBaseModel):
    request_id: str
    """Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    accounting row and its log lines."""

    cached: bool
    cache_age_s: Optional[int] = UNSET
    """Cache age in seconds; the key is absent when the response was not cached."""

    source: Source0XinsiderComLargeTradesApi
    completeness: Completeness0XinsiderComLargeTradesApi


class LargeTradeHistoryMetaDict(TypedDict):
    request_id: str
    cached: bool
    cache_age_s: NotRequired[int]
    source: Source0XinsiderComLargeTradesApiDict
    completeness: Completeness0XinsiderComLargeTradesApiDict
