from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .large_positions_updated_data import LargePositionsUpdatedData, LargePositionsUpdatedDataDict


class LargePositionsUpdatedRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["large_positions_updated"] = Field(default="large_positions_updated", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: LargePositionsUpdatedData
    """``large_positions_updated`` data: one large-positions refresh finished."""


class LargePositionsUpdatedRequestDict(TypedDict):
    id: str
    type_: Literal["large_positions_updated"]
    created_at: RFC3339DateTime
    data: LargePositionsUpdatedDataDict
