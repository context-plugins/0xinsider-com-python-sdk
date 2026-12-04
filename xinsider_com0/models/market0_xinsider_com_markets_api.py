from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Market0XinsiderComMarketsApi(SdkBaseModel):
    id: str
    condition_id: str
    title: str
    slug: str | None
    category: str | None
    platform: Literal["polymarket"] = "polymarket"
    """Provider platform. Always polymarket, or null when the row carries no stored value."""


class Market0XinsiderComMarketsApiDict(TypedDict):
    id: str
    condition_id: str
    title: str
    slug: str | None
    category: str | None
    platform: Literal["polymarket"]
