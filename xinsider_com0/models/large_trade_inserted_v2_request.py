from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .large_trade_inserted_v2_data import LargeTradeInsertedV2Data, LargeTradeInsertedV2DataDict


class LargeTradeInsertedV2Request(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["large_trade_inserted_v2"] = Field(default="large_trade_inserted_v2", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: LargeTradeInsertedV2Data
    """``large_trade_inserted_v2`` data (Pro and Max): one large trade, with the trade itself. The three amounts are
    decimal strings that keep the stored precision: parse them with a decimal library when the exact value matters. The
    endpoint's ``trade_filters`` decide which trades it receives."""


class LargeTradeInsertedV2RequestDict(TypedDict):
    id: str
    type_: Literal["large_trade_inserted_v2"]
    created_at: RFC3339DateTime
    data: LargeTradeInsertedV2DataDict
