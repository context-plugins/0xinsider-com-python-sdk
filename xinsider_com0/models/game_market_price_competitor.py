from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.price_provenance import PriceProvenanceOrStr


class GameMarketPriceCompetitor(SdkBaseModel):
    """One competitor-bound provider moneyline price. No YES/NO inference is required."""

    provider_id: Optional[int] = UNSET
    """The provider competitor id when identity is available."""

    label: str
    """The provider competitor label."""

    price: float
    """Unrounded provider price in [0, 1]."""

    price_provenance: PriceProvenanceOrStr
    """Which provider price observation supplies this leg."""


class GameMarketPriceCompetitorDict(TypedDict):
    provider_id: NotRequired[int]
    label: str
    price: float
    price_provenance: PriceProvenanceOrStr
