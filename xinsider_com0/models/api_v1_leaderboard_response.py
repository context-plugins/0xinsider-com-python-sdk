from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .leaderboard_entry import LeaderboardEntry, LeaderboardEntryDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1LeaderboardResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[LeaderboardEntry]
    has_more: bool
    next_cursor: Optional[str] = UNSET
    total: Optional[int] = UNSET
    """Total matching rows when the read model exposes a count; the key is absent when it does not."""

    meta: ResponseMeta


class ApiV1LeaderboardResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[LeaderboardEntryDict]
    has_more: bool
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    meta: ResponseMetaDict
