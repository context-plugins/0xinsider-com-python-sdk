from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .edge_hunter_market_context import EdgeHunterMarketContext, EdgeHunterMarketContextDict
from .edge_hunter_outcome import EdgeHunterOutcome, EdgeHunterOutcomeDict
from .edge_hunter_participant import EdgeHunterParticipant, EdgeHunterParticipantDict
from .edge_hunter_signal import EdgeHunterSignal, EdgeHunterSignalDict
from .enums.category_edge_hunter_row import CategoryEdgeHunterRowOrStr


class EdgeHunterRow(SdkBaseModel):
    """One full Max row from Edge Hunter. signal is populated on every row this endpoint returns. Identity and quotes
    preserve provider values; unknown values stay null."""

    rank: int
    state: Literal["full"] = "full"
    free: Literal[False] = False
    condition_id: str
    event_slug: str | None
    title: str | None
    category: CategoryEdgeHunterRowOrStr | None
    raw_category: str | None
    game_start_time: RFC3339DateTime | None
    volume: float | None
    """Cumulative provider taker volume in shares, not cash in USD. Null when unavailable."""

    participants: list[EdgeHunterParticipant]
    image: str | None
    outcomes: list[EdgeHunterOutcome]
    signal: EdgeHunterSignal | None
    market_context: EdgeHunterMarketContext | None
    """Required nullable frozen metadata context. Null only during the legacy-generation transition; selected reads
    require sidecar readiness and fail closed with 503 instead."""


class EdgeHunterRowDict(TypedDict):
    rank: int
    state: Literal["full"]
    free: Literal[False]
    condition_id: str
    event_slug: str | None
    title: str | None
    category: CategoryEdgeHunterRowOrStr | None
    raw_category: str | None
    game_start_time: RFC3339DateTime | None
    volume: float | None
    participants: list[EdgeHunterParticipantDict]
    image: str | None
    outcomes: list[EdgeHunterOutcomeDict]
    signal: EdgeHunterSignalDict | None
    market_context: EdgeHunterMarketContextDict | None
