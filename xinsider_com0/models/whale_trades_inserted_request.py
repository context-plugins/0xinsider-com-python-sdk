from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .large_trades_inserted_data import LargeTradesInsertedData, LargeTradesInsertedDataDict


class WhaleTradesInsertedRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["whale_trades_inserted"] = Field(default="whale_trades_inserted", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: LargeTradesInsertedData
    """``large_trades_inserted`` data (Pro and Max): new large trades were ingested. It carries a count and no trade;
    subscribe to ``large_trade_inserted_v2`` for the trade itself. The deprecated spelling ``whale_trades_inserted``
    delivers the same object until its sunset on 2027-02-01 (#29352)."""


class WhaleTradesInsertedRequestDict(TypedDict):
    id: str
    type_: Literal["whale_trades_inserted"]
    created_at: RFC3339DateTime
    data: LargeTradesInsertedDataDict
