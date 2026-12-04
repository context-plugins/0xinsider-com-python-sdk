from __future__ import annotations

from typing import Any, Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .market0_xinsider_com_insider_radar_api import (
    Market0XinsiderComInsiderRadarApi,
    Market0XinsiderComInsiderRadarApiDict,
)
from .scores0_xinsider_com_insider_radar_api import (
    Scores0XinsiderComInsiderRadarApi,
    Scores0XinsiderComInsiderRadarApiDict,
)
from .trader0_xinsider_com_insider_radar_api import (
    Trader0XinsiderComInsiderRadarApi,
    Trader0XinsiderComInsiderRadarApiDict,
)


class SuspiciousTrade(SdkBaseModel):
    id: str
    """Prefixed ID (rf_...)."""

    suspicion_score: float
    """Stored score that met the live flag threshold."""

    severity: Literal["flag"] = "flag"
    """The live scorer persists one threshold class."""

    trader: Trader0XinsiderComInsiderRadarApi
    market: Market0XinsiderComInsiderRadarApi
    scores: Scores0XinsiderComInsiderRadarApi
    evidence: Any
    """Stored whale_alerts.suspicion_signals JSON from the scorer."""

    created_at: RFC3339DateTime
    """Stored trade timestamp."""


class SuspiciousTradeDict(TypedDict):
    id: str
    suspicion_score: float
    severity: Literal["flag"]
    trader: Trader0XinsiderComInsiderRadarApiDict
    market: Market0XinsiderComInsiderRadarApiDict
    scores: Scores0XinsiderComInsiderRadarApiDict
    evidence: Any
    created_at: RFC3339DateTime
