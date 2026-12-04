from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_market_holders_market import StatusMarketHoldersMarketOrStr


class MarketHoldersMarket(SdkBaseModel):
    id: str
    """``mkt_``-prefixed market id."""

    condition_id: str
    title: str | None
    slug: Optional[str] = UNSET
    event_slug: Optional[str] = UNSET
    category: str | None
    """The canonical category bucket ``category_win_rate`` is measured in."""

    outcome_yes: str | None
    outcome_no: str | None
    token_id_yes: str | None
    token_id_no: str | None
    end_date: Optional[RFC3339DateTime] = UNSET
    status: StatusMarketHoldersMarketOrStr
    """A settled market's roster is whatever the provider still lists as open; it empties as holders redeem."""


class MarketHoldersMarketDict(TypedDict):
    id: str
    condition_id: str
    title: str | None
    slug: NotRequired[str]
    event_slug: NotRequired[str]
    category: str | None
    outcome_yes: str | None
    outcome_no: str | None
    token_id_yes: str | None
    token_id_no: str | None
    end_date: NotRequired[RFC3339DateTime]
    status: StatusMarketHoldersMarketOrStr
