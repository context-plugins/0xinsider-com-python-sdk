from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.side0_xinsider_com_markets_api import Side0XinsiderComMarketsApiOrStr


class TopPosition(SdkBaseModel):
    id: str
    address: str
    username: str | None
    grade: str | None
    side: Side0XinsiderComMarketsApiOrStr
    token_id: str | None
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for this outcome; null when unavailable (e.g.
    unsynced markets)."""

    size_usd: float


class TopPositionDict(TypedDict):
    id: str
    address: str
    username: str | None
    grade: str | None
    side: Side0XinsiderComMarketsApiOrStr
    token_id: str | None
    size_usd: float
