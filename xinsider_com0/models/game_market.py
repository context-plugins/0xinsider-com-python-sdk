from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.side0_xinsider_com_games_api import Side0XinsiderComGamesApiOrStr
from .game_market_prices_game_market import GameMarketPricesGameMarket, GameMarketPricesGameMarketDict


class GameMarket(SdkBaseModel):
    """One Polymarket market linked to this game."""

    id: str
    """The mkt_-prefixed market id every other V1 response uses."""

    condition_id: str
    """The raw provider condition id."""

    platform: Literal["polymarket"] = "polymarket"
    """Always polymarket."""

    slug: Optional[str] = UNSET
    """The provider's market slug. Omitted when the provider sent none."""

    sports_market_type: Optional[str] = UNSET
    """The provider's own market type, for example moneyline or spread. Omitted when the provider sent none. Not an
    enum: the provider owns this vocabulary and adds to it."""

    side: Optional[Side0XinsiderComGamesApiOrStr] = UNSET
    """Which side of the game this market's YES leg pays. Soccer 1X2 legs are explicitly classified as home, draw or
    away by the provider projection. draw is a real value, not a competitor. Omitted when the provider projection cannot
    classify the leg, which is not the same as other."""

    outcome_yes: Optional[str] = UNSET
    """The provider's label for the YES outcome. Omitted when the provider sent none."""

    outcome_no: Optional[str] = UNSET
    """The provider's label for the NO outcome. Omitted when the provider sent none."""

    outcome_token_ids: Optional[list[str]] = UNSET
    """Polymarket CLOB token ids in the provider's own outcome-index order. Omitted when the provider has published none
    for this market."""

    prices: Optional[GameMarketPricesGameMarket] = UNSET
    """Default provider moneyline state. Omitted when this market has no classified moneyline projection; incomplete and
    invalid projections remain explicit."""


class GameMarketDict(TypedDict):
    id: str
    condition_id: str
    platform: Literal["polymarket"]
    slug: NotRequired[str]
    sports_market_type: NotRequired[str]
    side: NotRequired[Side0XinsiderComGamesApiOrStr]
    outcome_yes: NotRequired[str]
    outcome_no: NotRequired[str]
    outcome_token_ids: NotRequired[list[str]]
    prices: NotRequired[GameMarketPricesGameMarketDict]
