from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Market0XinsiderComInsiderRadarApi(SdkBaseModel):
    id: str
    condition_id: str
    title: str | None
    """Canonical market question when available."""


class Market0XinsiderComInsiderRadarApiDict(TypedDict):
    id: str
    condition_id: str
    title: str | None
