from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.game_market_price_binding_provenance import GameMarketPriceBindingProvenanceOrStr
from .enums.reason_game_market_price_invalid import ReasonGameMarketPriceInvalidOrStr


class GameMarketPriceInvalid(SdkBaseModel):
    """The provider moneyline pair is invalid; no numeric pair is invented."""

    state: Literal["invalid"] = "invalid"
    reason: ReasonGameMarketPriceInvalidOrStr
    competitor_a_is_yes: Optional[bool] = UNSET
    """Whether competitor A is the provider YES leg."""

    competitor_a_provider_id: Optional[int] = UNSET
    """The provider competitor id when identity is available."""

    competitor_b_provider_id: Optional[int] = UNSET
    """The provider competitor id when identity is available."""

    binding_provenance: Optional[GameMarketPriceBindingProvenanceOrStr] = UNSET
    """How the existing sports-board writer bound prices to competitors."""


class GameMarketPriceInvalidDict(TypedDict):
    state: Literal["invalid"]
    reason: ReasonGameMarketPriceInvalidOrStr
    competitor_a_is_yes: NotRequired[bool]
    competitor_a_provider_id: NotRequired[int]
    competitor_b_provider_id: NotRequired[int]
    binding_provenance: NotRequired[GameMarketPriceBindingProvenanceOrStr]
