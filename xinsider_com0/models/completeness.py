from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status0_xinsider_com_events_api import Status0XinsiderComEventsApiOrStr


class Completeness(SdkBaseModel):
    status: Status0XinsiderComEventsApiOrStr
    """complete: the page carries every durable event matching the filters after the cursor below the commit horizon, up
    to limit. caught_up: nothing matching after the cursor is visible below the horizon; read pending_beyond_horizon to
    tell an idle stream from held rows, and note next_cursor has still advanced to the horizon."""

    reason: str


class CompletenessDict(TypedDict):
    status: Status0XinsiderComEventsApiOrStr
    reason: str
