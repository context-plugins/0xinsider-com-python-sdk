from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .live_sports_updated_data import LiveSportsUpdatedData, LiveSportsUpdatedDataDict


class LiveSportsUpdatedRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["live_sports_updated"] = Field(default="live_sports_updated", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: LiveSportsUpdatedData
    """``live_sports_updated`` data: one bounded pulse for one live game. A pulse fires when a material field moved
    since this game's previous delivered pulse (``scores``, ``status``, ``period``, ``live``, ``ended``), at most once
    per game per 20 seconds. A ``live`` or ``ended`` transition is exempt from that interval, and the game clock alone
    never fires a pulse. Suppressed frames are folded into the next pulse's ``changed``, and its body carries the
    current state."""


class LiveSportsUpdatedRequestDict(TypedDict):
    id: str
    type_: Literal["live_sports_updated"]
    created_at: RFC3339DateTime
    data: LiveSportsUpdatedDataDict
