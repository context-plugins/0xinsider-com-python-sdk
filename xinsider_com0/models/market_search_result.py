from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_active import StatusActiveOrStr


class MarketSearchResult(SdkBaseModel):
    id: str
    condition_id: str
    title: str
    slug: str | None
    category: str | None
    platform: Literal["polymarket"] = "polymarket"
    """Provider platform. Always polymarket, or null when the row carries no stored value."""

    status: StatusActiveOrStr
    """closed once Polymarket has closed trading or the market has resolved; active otherwise. The same rule labels a
    market on markets/search, markets/explore and market/{condition_id}/snapshot."""


class MarketSearchResultDict(TypedDict):
    id: str
    condition_id: str
    title: str
    slug: str | None
    category: str | None
    platform: Literal["polymarket"]
    status: StatusActiveOrStr
