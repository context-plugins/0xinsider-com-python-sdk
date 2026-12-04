from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.min_grade0_xinsider_com_webhooks_api import MinGrade0XinsiderComWebhooksApiOrStr


class LargeTradeSubscriptionFilters(SdkBaseModel):
    """All present fields narrow large_trade_inserted_v2 delivery. Grade is observed at publication; ungraded trades do
    not match min_grade. An empty object matches every large trade."""

    model_config = ConfigDict(extra="forbid")

    condition_id: Optional[str] = UNSET
    """Raw provider condition ID or mkt_-prefixed market ID."""

    wallet: Optional[str] = UNSET
    """Polymarket wallet address; matching is case-insensitive."""

    min_grade: Optional[MinGrade0XinsiderComWebhooksApiOrStr] = UNSET
    """S is best; ungraded trades do not match."""

    min_size_usd: Optional[str] = UNSET
    """Positive USD notional as an exact decimal string."""


class LargeTradeSubscriptionFiltersDict(TypedDict):
    condition_id: NotRequired[str]
    wallet: NotRequired[str]
    min_grade: NotRequired[MinGrade0XinsiderComWebhooksApiOrStr]
    min_size_usd: NotRequired[str]
