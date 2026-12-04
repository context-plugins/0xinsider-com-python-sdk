from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Scores0XinsiderComInsiderRadarApi(SdkBaseModel):
    timing: float | None
    """Null because the live scorer does not record this component."""

    edge: float | None
    """Null because the live scorer does not record this component."""

    size: float | None
    """Numeric evidence.size when recorded; otherwise null."""

    fresh_wallet: float | None
    """Numeric evidence.fresh when recorded; otherwise null."""


class Scores0XinsiderComInsiderRadarApiDict(TypedDict):
    timing: float | None
    edge: float | None
    size: float | None
    fresh_wallet: float | None
