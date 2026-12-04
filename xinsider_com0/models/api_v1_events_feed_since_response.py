from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .event_replay_event import EventReplayEvent, EventReplayEventDict
from .event_replay_meta import EventReplayMeta, EventReplayMetaDict


class ApiV1EventsFeedSinceResponse(SdkBaseModel):
    object_: Literal["event_replay"] = Field(default="event_replay", alias="object")
    data: list[EventReplayEvent]
    has_more: bool
    next_cursor: str
    meta: EventReplayMeta


class ApiV1EventsFeedSinceResponseDict(TypedDict):
    object_: Literal["event_replay"]
    data: list[EventReplayEventDict]
    has_more: bool
    next_cursor: str
    meta: EventReplayMetaDict
