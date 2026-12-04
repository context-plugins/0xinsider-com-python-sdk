from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MarketSmartMoneyFlowMarket(SdkBaseModel):
    id: str
    condition_id: str
    title: str | None
    slug: str | None
    category: str | None
    platform: Literal["polymarket"] = "polymarket"
    """Provider platform. Always polymarket, or null when the row carries no stored value."""


class MarketSmartMoneyFlowMarketDict(TypedDict):
    id: str
    condition_id: str
    title: str | None
    slug: str | None
    category: str | None
    platform: Literal["polymarket"]
