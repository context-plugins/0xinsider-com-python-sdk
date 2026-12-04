from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_sports import StatusSportsOrStr
from .live_score import LiveScore, LiveScoreDict


class Sports(SdkBaseModel):
    status: StatusSportsOrStr
    source: str
    live_match_key: Optional[str] = UNSET
    live_league_key: Optional[str] = UNSET
    live_score: Optional[LiveScore] = UNSET
    """Live-score period and elapsed may be omitted when unavailable (older responses use null). A score entry may omit
    full_name when it equals team; fall back to team. Distinct aliases and score admission markers are preserved. For
    live esports, scores[].map_score retains an available pair through an update omitting both sides only within the
    same live map, series format and series totals. Map changes and final state follow current provider updates; absent
    detail remains unavailable. Optional tennis_points supplies independently sourced current-game points and serving
    side; absence means unavailable. Compatible unexpired tennis_points survives temporary supplemental snapshot
    unavailability or contention; expiry and set/game mismatch still clear it."""

    reason: Optional[str] = UNSET


class SportsDict(TypedDict):
    status: StatusSportsOrStr
    source: str
    live_match_key: NotRequired[str]
    live_league_key: NotRequired[str]
    live_score: NotRequired[LiveScoreDict]
    reason: NotRequired[str]
