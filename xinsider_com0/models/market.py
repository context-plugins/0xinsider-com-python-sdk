from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Market(SdkBaseModel):
    id: str
    condition_id: str
    title: str
    slug: Optional[str] = UNSET
    category: Optional[str] = UNSET
    """Provider-backed market_canonical category."""


class MarketDict(TypedDict):
    id: str
    condition_id: str
    title: str
    slug: NotRequired[str]
    category: NotRequired[str]
