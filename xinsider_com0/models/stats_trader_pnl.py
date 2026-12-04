from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .all import All, AllDict
from .d7 import D7, D7Dict


class StatsTraderPnl(SdkBaseModel):
    """Pre-derived period stats. Present unless the request's ``sections`` excluded it. Always the published
    all/90d/30d/7d windows over the full stored history; ``from``/``to`` never recompute them over the request's
    range."""

    all: All
    d90: D7
    d30: D7
    d7: D7


class StatsTraderPnlDict(TypedDict):
    all: AllDict
    d90: D7Dict
    d30: D7Dict
    d7: D7Dict
