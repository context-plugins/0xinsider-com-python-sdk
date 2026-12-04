from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.serving_side import ServingSideOrStr


class TennisPoints(SdkBaseModel):
    """Optional current-game tennis facts from API-Tennis, aligned with live_score.scores display order. These facts
    have their own revision and expiry; Polymarket remains the source of sets, match status, period, and the outer
    live-score revision. New observations require corroborated identity, current set/games, and live state. Where
    Polymarket publishes no score (tennis doubles, whose live_score reads one 0-0 set throughout), the group binds on
    both pairs' names, the tour, the date and API-Tennis's live flag, and carries set_games, the provider's set score
    for the match. Cached responses and replayed frames may still carry expired facts, so clients must enforce
    expires_at."""

    source: Literal["api_tennis"] = "api_tennis"
    match_key: int
    """API-Tennis match ID. This is not a Polymarket market or event ID."""

    player_keys: list[int]
    """API-Tennis player IDs in the same first/second order as live_score.scores. These are not Polymarket team IDs."""

    points: list[str]
    """Current-game point values in first/second order. Read strings, including A for advantage and numeric tiebreak
    points. Missing points are not zero."""

    serving_side: Optional[ServingSideOrStr] = UNSET
    """The serving player in live_score.scores display order. Omitted when API-Tennis does not identify the server."""

    source_revision: int
    """Orders only the tennis_points group for the same match. Never compare this with live_score.source_revision."""

    observed_at: RFC3339DateTime
    """When 0xinsider observed these API-Tennis facts. This is not a timestamp from the court."""

    expires_at: RFC3339DateTime
    """Stop displaying the point group at this instant, even if the enclosing score remains fresh. The group expires 30
    seconds after observed_at."""

    set_number: int
    """Current set number. Display points only while this matches the enclosing scoreboard, unless set_games is
    present."""

    games: list[int]
    """Current-set games in first/second order. Display points only while these match the enclosing scoreboard, unless
    set_games is present."""

    set_games: Optional[list[list[int]]] = UNSET
    """API-Tennis games in every listed set, first set first, each in first/second order. Present only when Polymarket
    publishes no score for the match (tennis doubles): display these as the set score, and discard the group once
    live_score carries a nonzero game. A deciding match tie-break is listed as games, for example 9-5. Omitted for every
    other match."""


class TennisPointsDict(TypedDict):
    source: Literal["api_tennis"]
    match_key: int
    player_keys: list[int]
    points: list[str]
    serving_side: NotRequired[ServingSideOrStr]
    source_revision: int
    observed_at: RFC3339DateTime
    expires_at: RFC3339DateTime
    set_number: int
    games: list[int]
    set_games: NotRequired[list[list[int]]]
