from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Trader0XinsiderComInsiderRadarApi(SdkBaseModel):
    id: str
    address: str
    username: str | None


class Trader0XinsiderComInsiderRadarApiDict(TypedDict):
    id: str
    address: str
    username: str | None
