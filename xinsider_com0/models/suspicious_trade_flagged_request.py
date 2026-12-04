from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .suspicious_trade_flagged_data import SuspiciousTradeFlaggedData, SuspiciousTradeFlaggedDataDict


class SuspiciousTradeFlaggedRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["suspicious_trade_flagged"] = Field(default="suspicious_trade_flagged", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: SuspiciousTradeFlaggedData
    """``suspicious_trade_flagged`` data (Pro and Max): a trade's suspicion score crossed the flag threshold for the
    first time. The deprecated spelling ``insider_radar_flag_raised`` delivers the same object until its sunset on
    2027-02-01 (#29352)."""


class SuspiciousTradeFlaggedRequestDict(TypedDict):
    id: str
    type_: Literal["suspicious_trade_flagged"]
    created_at: RFC3339DateTime
    data: SuspiciousTradeFlaggedDataDict
