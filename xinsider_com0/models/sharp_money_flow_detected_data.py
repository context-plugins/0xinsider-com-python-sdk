from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.dominant_side import DominantSideOrStr
from .enums.grade_floor import GradeFloorOrStr


class SharpMoneyFlowDetectedData(SdkBaseModel):
    """``sharp_money_flow_detected`` data (Pro and Max): ranked-trader net flow on a market crossed the threshold. The
    deprecated spelling ``smart_money_flow_detected`` delivers the same object until its sunset on 2027-02-01
    (#29352)."""

    condition_id: str
    """Polymarket condition id of the market."""

    net_flow_usd: float
    """Signed ranked-trader net flow in USD over ``window``: positive is net into YES, negative net into NO."""

    abs_net_flow_usd: float
    """Absolute value of ``net_flow_usd``, the magnitude compared with the threshold."""

    dominant_side: DominantSideOrStr
    """``yes`` when ``net_flow_usd`` is 0 or more, else ``no``."""

    grade_floor: GradeFloorOrStr
    """Minimum trader grade included in the flow."""

    whale_trade_count: int
    """Ranked-trader large fills that make up the flow."""

    window: str
    """Window the flow was aggregated over, for example ``24h``."""


class SharpMoneyFlowDetectedDataDict(TypedDict):
    condition_id: str
    net_flow_usd: float
    abs_net_flow_usd: float
    dominant_side: DominantSideOrStr
    grade_floor: GradeFloorOrStr
    whale_trade_count: int
    window: str
