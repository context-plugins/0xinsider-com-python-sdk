from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.game_market_price_binding_provenance import GameMarketPriceBindingProvenanceOrStr
from .enums.reason0_xinsider_com_games_api import Reason0XinsiderComGamesApiOrStr


class GameMarketPriceIncomplete(SdkBaseModel):
    """The provider moneyline pair is incomplete; no numeric pair is invented."""

    state: Literal["incomplete"] = "incomplete"
    reason: Reason0XinsiderComGamesApiOrStr
    competitor_a_is_yes: Optional[bool] = UNSET
    """Whether competitor A is the provider YES leg."""

    competitor_a_provider_id: Optional[int] = UNSET
    """The provider competitor id when identity is available."""

    competitor_b_provider_id: Optional[int] = UNSET
    """The provider competitor id when identity is available."""

    binding_provenance: Optional[GameMarketPriceBindingProvenanceOrStr] = UNSET
    """How the existing sports-board writer bound prices to competitors."""


class GameMarketPriceIncompleteDict(TypedDict):
    state: Literal["incomplete"]
    reason: Reason0XinsiderComGamesApiOrStr
    competitor_a_is_yes: NotRequired[bool]
    competitor_a_provider_id: NotRequired[int]
    competitor_b_provider_id: NotRequired[int]
    binding_provenance: NotRequired[GameMarketPriceBindingProvenanceOrStr]
