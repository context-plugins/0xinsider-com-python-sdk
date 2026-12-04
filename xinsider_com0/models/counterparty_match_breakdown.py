from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.match_type import MatchTypeOrStr


class CounterpartyMatchBreakdown(SdkBaseModel):
    match_type: MatchTypeOrStr
    maker_fill_count: int
    filled_shares: str
    """Exact decimal shares."""


class CounterpartyMatchBreakdownDict(TypedDict):
    match_type: MatchTypeOrStr
    maker_fill_count: int
    filled_shares: str
