from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status0_xinsider_com_markets_api import Status0XinsiderComMarketsApiOrStr


class TrustCompleteness(SdkBaseModel):
    """Whether the described value or result set is complete for its stated contract."""

    status: Status0XinsiderComMarketsApiOrStr
    detail: Optional[str] = UNSET


class TrustCompletenessDict(TypedDict):
    status: Status0XinsiderComMarketsApiOrStr
    detail: NotRequired[str]
