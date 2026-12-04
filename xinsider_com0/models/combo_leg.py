from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .combo_leg_market import ComboLegMarket, ComboLegMarketDict
from .enums.state import StateOrStr


class ComboLeg(SdkBaseModel):
    leg_index: int
    outcome_index: int
    module_id: int
    state: StateOrStr
    market: ComboLegMarket


class ComboLegDict(TypedDict):
    leg_index: int
    outcome_index: int
    module_id: int
    state: StateOrStr
    market: ComboLegMarketDict
