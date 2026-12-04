from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .sharp_money_flow_detected_data import SharpMoneyFlowDetectedData, SharpMoneyFlowDetectedDataDict


class SharpMoneyFlowDetectedRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["sharp_money_flow_detected"] = Field(default="sharp_money_flow_detected", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: SharpMoneyFlowDetectedData
    """``sharp_money_flow_detected`` data (Pro and Max): ranked-trader net flow on a market crossed the threshold. The
    deprecated spelling ``smart_money_flow_detected`` delivers the same object until its sunset on 2027-02-01
    (#29352)."""


class SharpMoneyFlowDetectedRequestDict(TypedDict):
    id: str
    type_: Literal["sharp_money_flow_detected"]
    created_at: RFC3339DateTime
    data: SharpMoneyFlowDetectedDataDict
