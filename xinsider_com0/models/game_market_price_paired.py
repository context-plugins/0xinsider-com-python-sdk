from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.game_market_price_binding_provenance import GameMarketPriceBindingProvenanceOrStr
from .game_market_price_competitor import GameMarketPriceCompetitor, GameMarketPriceCompetitorDict


class GameMarketPricePaired(SdkBaseModel):
    """A validated provider moneyline pair bound to the two competitors."""

    state: Literal["paired"] = "paired"
    competitor_a: GameMarketPriceCompetitor
    """One competitor-bound provider moneyline price. No YES/NO inference is required."""

    competitor_b: GameMarketPriceCompetitor
    """One competitor-bound provider moneyline price. No YES/NO inference is required."""

    competitor_a_is_yes: bool
    """Whether competitor A is the provider YES leg."""

    binding_provenance: GameMarketPriceBindingProvenanceOrStr
    """How the existing sports-board writer bound prices to competitors."""


class GameMarketPricePairedDict(TypedDict):
    state: Literal["paired"]
    competitor_a: GameMarketPriceCompetitorDict
    competitor_b: GameMarketPriceCompetitorDict
    competitor_a_is_yes: bool
    binding_provenance: GameMarketPriceBindingProvenanceOrStr
