from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.side_suspicious_trade_flagged_data import SideSuspiciousTradeFlaggedDataOrStr
from .enums.track import TrackOrStr


class SuspiciousTradeFlaggedData(SdkBaseModel):
    """``suspicious_trade_flagged`` data (Pro and Max): a trade's suspicion score crossed the flag threshold for the
    first time. The deprecated spelling ``insider_radar_flag_raised`` delivers the same object until its sunset on
    2027-02-01 (#29352)."""

    trade_id: int
    """Numeric id of the flagged trade, a JSON number. It is the ``id`` that ``GET /api/v1/large-trades/{id}``
    accepts."""

    wallet: str
    """Address of the wallet that made the trade."""

    trader_id: int
    """0xinsider's numeric id for the wallet."""

    condition_id: str
    """Polymarket condition id of the market."""

    suspicion_score: float
    """The suspicion score, 0 to 100, that crossed the threshold."""

    track: TrackOrStr
    """The scoring track that raised the flag."""

    side: SideSuspiciousTradeFlaggedDataOrStr
    """Outcome side the flagged fill took."""

    size: float
    """Share count of the flagged fill."""

    price: float
    """Fill price of the flagged trade."""


class SuspiciousTradeFlaggedDataDict(TypedDict):
    trade_id: int
    wallet: str
    trader_id: int
    condition_id: str
    suspicion_score: float
    track: TrackOrStr
    side: SideSuspiciousTradeFlaggedDataOrStr
    size: float
    price: float
