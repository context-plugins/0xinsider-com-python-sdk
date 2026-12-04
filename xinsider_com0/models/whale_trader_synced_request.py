from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .trader_synced_data import TraderSyncedData, TraderSyncedDataDict


class WhaleTraderSyncedRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["whale_trader_synced"] = Field(default="whale_trader_synced", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: TraderSyncedData
    """``trader_synced`` data: a tracked wallet finished a sync pass and has a fresh grade. The deprecated spelling
    ``whale_trader_synced`` delivers the same object until its sunset on 2027-02-01 (#29352)."""


class WhaleTraderSyncedRequestDict(TypedDict):
    id: str
    type_: Literal["whale_trader_synced"]
    created_at: RFC3339DateTime
    data: TraderSyncedDataDict
