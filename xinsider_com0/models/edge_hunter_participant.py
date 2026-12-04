from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EdgeHunterParticipant(SdkBaseModel):
    provider_id: Optional[int] = UNSET
    logo: Optional[str] = UNSET
    logo_mark_dark: Optional[bool] = UNSET
    color: Optional[str] = UNSET
    headshot: Optional[str] = UNSET
    headshot_revision: Optional[int] = UNSET
    tour: Optional[str] = UNSET
    name: str


class EdgeHunterParticipantDict(TypedDict):
    provider_id: NotRequired[int]
    logo: NotRequired[str]
    logo_mark_dark: NotRequired[bool]
    color: NotRequired[str]
    headshot: NotRequired[str]
    headshot_revision: NotRequired[int]
    tour: NotRequired[str]
    name: str
