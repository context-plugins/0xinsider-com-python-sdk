from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Market0XinsiderComLargePositionsApi(SdkBaseModel):
    id: str
    """Prefixed ID (``mkt_...``)."""

    condition_id: str
    title: Optional[str] = UNSET
    slug: Optional[str] = UNSET
    event_slug: Optional[str] = UNSET
    category: Optional[str] = UNSET


class Market0XinsiderComLargePositionsApiDict(TypedDict):
    id: str
    condition_id: str
    title: NotRequired[str]
    slug: NotRequired[str]
    event_slug: NotRequired[str]
    category: NotRequired[str]
