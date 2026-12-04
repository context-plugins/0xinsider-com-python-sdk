from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Market0XinsiderComPositionsApi(SdkBaseModel):
    id: str
    """Prefixed ID (``mkt_...``)."""

    condition_id: str
    title: str
    slug: Optional[str] = UNSET
    event_slug: Optional[str] = UNSET
    category: Optional[str] = UNSET
    """Provider-backed market_canonical category."""

    outcome_label: Optional[str] = UNSET
    """Provider-reported outcome label (e.g. team name for sports). Separate from ``side`` because provider labels can
    diverge from the binary Yes/No axis."""

    end_date: Optional[RFC3339DateTime] = UNSET


class Market0XinsiderComPositionsApiDict(TypedDict):
    id: str
    condition_id: str
    title: str
    slug: NotRequired[str]
    event_slug: NotRequired[str]
    category: NotRequired[str]
    outcome_label: NotRequired[str]
    end_date: NotRequired[RFC3339DateTime]
