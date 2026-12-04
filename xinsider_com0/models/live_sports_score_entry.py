from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LiveSportsScoreEntry(SdkBaseModel):
    """One side's score line inside a ``live_sports_updated`` pulse."""

    team: str
    """Team name, ordered for the league (away first where the league reads that way)."""

    score: str
    """This side's score as the provider sends it."""

    map_score: Optional[str] = UNSET
    """Esports series only: this side's current-map score. Absent on other sports."""


class LiveSportsScoreEntryDict(TypedDict):
    team: str
    score: str
    map_score: NotRequired[str]
