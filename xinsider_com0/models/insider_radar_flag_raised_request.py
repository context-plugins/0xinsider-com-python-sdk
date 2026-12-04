from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .suspicious_trade_flagged_data import SuspiciousTradeFlaggedData, SuspiciousTradeFlaggedDataDict


class InsiderRadarFlagRaisedRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["insider_radar_flag_raised"] = Field(default="insider_radar_flag_raised", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: SuspiciousTradeFlaggedData
    """``suspicious_trade_flagged`` data (Pro and Max): a trade's suspicion score crossed the flag threshold for the
    first time. The deprecated spelling ``insider_radar_flag_raised`` delivers the same object until its sunset on
    2027-02-01 (#29352)."""


class InsiderRadarFlagRaisedRequestDict(TypedDict):
    id: str
    type_: Literal["insider_radar_flag_raised"]
    created_at: RFC3339DateTime
    data: SuspiciousTradeFlaggedDataDict
