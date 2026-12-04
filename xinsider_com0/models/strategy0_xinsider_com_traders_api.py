from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Strategy0XinsiderComTradersApi(SdkBaseModel):
    strategy_type: str
    """Observed trading style identifier. New rows use two_sided, category_focused, high_activity, diversified, mixed,
    or unclassified, counted over the wallet's sports and esports markets only. Historical identifiers remain readable
    during normal reclassification; style does not predict skill or intent."""

    description: Optional[str] = UNSET
    confidence: Optional[float] = UNSET


class Strategy0XinsiderComTradersApiDict(TypedDict):
    strategy_type: str
    description: NotRequired[str]
    confidence: NotRequired[float]
