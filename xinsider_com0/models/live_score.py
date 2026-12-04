from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tennis_points import TennisPoints, TennisPointsDict


class LiveScore(SdkBaseModel):
    """Live-score period and elapsed may be omitted when unavailable (older responses use null). A score entry may omit
    full_name when it equals team; fall back to team. Distinct aliases and score admission markers are preserved. For
    live esports, scores[].map_score retains an available pair through an update omitting both sides only within the
    same live map, series format and series totals. Map changes and final state follow current provider updates; absent
    detail remains unavailable. Optional tennis_points supplies independently sourced current-game points and serving
    side; absence means unavailable. Compatible unexpired tennis_points survives temporary supplemental snapshot
    unavailability or contention; expiry and set/game mismatch still clear it."""

    tennis_points: Optional[TennisPoints] = UNSET
    """Optional current-game tennis facts from API-Tennis, aligned with live_score.scores display order. These facts
    have their own revision and expiry; Polymarket remains the source of sets, match status, period, and the outer
    live-score revision. New observations require corroborated identity, current set/games, and live state. Where
    Polymarket publishes no score (tennis doubles, whose live_score reads one 0-0 set throughout), the group binds on
    both pairs' names, the tour, the date and API-Tennis's live flag, and carries set_games, the provider's set score
    for the match. Cached responses and replayed frames may still carry expired facts, so clients must enforce
    expires_at."""


class LiveScoreDict(TypedDict):
    tennis_points: NotRequired[TennisPointsDict]
