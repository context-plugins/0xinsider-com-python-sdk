from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .explore_market import ExploreMarket, ExploreMarketDict


class ExploreGroup(SdkBaseModel):
    type_: Literal["group"] = Field(default="group", alias="type")
    event_slug: str
    parent_title: str
    image: str | None
    platform: Literal["polymarket"] = "polymarket"
    """Provider platform. Always polymarket, or null when the row carries no stored value."""

    category: str | None
    markets: list[ExploreMarket]
    """Markets in the event cluster, ranked by volume with condition_id as the tie-breaker. The selected representative
    is retained within the 12-market cap."""

    rep_volume: float | None
    """The volume of the group's highest-volume market, which is markets[0]: the same figure as that market's volume,
    Polymarket's cumulative taker volume in shares rather than cash. Null when unavailable."""

    rep_large_trades: int | None
    """Canonical key since #16304; rep_whales is its deprecated spelling, emitted beside it with the same value until
    its sunset on 2027-02-01 (#29352)."""

    rep_whales: int | None
    """Deprecated spelling of rep_large_trades, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    removed from V1 on that date; read rep_large_trades."""


class ExploreGroupDict(TypedDict):
    type_: Literal["group"]
    event_slug: str
    parent_title: str
    image: str | None
    platform: Literal["polymarket"]
    category: str | None
    markets: list[ExploreMarketDict]
    rep_volume: float | None
    rep_large_trades: int | None
    rep_whales: int | None
