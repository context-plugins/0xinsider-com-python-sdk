from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .game_competitor import GameCompetitor, GameCompetitorDict
from .game_coverage import GameCoverage, GameCoverageDict
from .game_freshness import GameFreshness, GameFreshnessDict
from .game_market import GameMarket, GameMarketDict
from .game_status import GameStatus, GameStatusDict


class Game(SdkBaseModel):
    """One sports or esports game: both sides, its schedule, provider status, linked Polymarket markets and their
    available provider moneyline price states. Assembled from the same provider-first live and upcoming projections the
    site's boards use, with no request-time provider fan-out."""

    object_: Literal["game"] = Field(default="game", alias="object")
    event_slug: str
    """The game's identity, for example mlb-mil-cin-2026-06-22. The same key the live_sports_updated webhook pulse
    carries and the same key /api/v1/games/{event_slug} takes."""

    game_id: Optional[str] = UNSET
    """The provider's Gamma gameId, as a string. Omitted when the canonical owner has no single value for this slug: the
    provider stamps one gameId across an event's derivative siblings, so an ambiguous read is reported as unknown rather
    than guessed."""

    sport: Optional[str] = UNSET
    """The canonical sport bucket, for example Soccer or Table Tennis. Omitted when neither the board scope nor the
    provider category names one."""

    league: Optional[str] = UNSET
    """The league tag, for example nfl or epl. Omitted for a sport served as one whole bucket with no league scope."""

    title: Optional[str] = UNSET
    """The provider's event title. Omitted when the provider sent none."""

    scheduled_at: Optional[RFC3339DateTime] = UNSET
    """Kickoff in UTC, as the provider supplied it. Omitted when the provider published none; coverage.schedule then
    reads unavailable."""

    status: GameStatus
    """Where the game is in its own life, as the provider reports it. A postponement, a cancellation and a suspension
    each keep their own state, so a client can tell a game that will be played later from one that never will be."""

    competitors: list[GameCompetitor]
    """Both sides, in the provider's own order. For a team league the provider lists the home side first. Empty when the
    provider identified neither side."""

    series_format: Optional[str] = UNSET
    """The esports series length, for example Bo3. Omitted for everything else."""

    draw_offered: bool
    """Whether this read includes a market classified as paying on a draw, including soccer's independent 1X2 draw leg.
    Read this instead of assuming a two-outcome moneyline."""

    markets: list[GameMarket]
    """Every market this read linked to the game, ordered by condition_id."""

    freshness: GameFreshness
    """How current this game's facts are. Independent per source: the board half that produced the game, and the
    live-score frame that produced its scores."""

    coverage: GameCoverage
    """What this game's read actually supplied, so a client branches on coverage instead of on a missing key."""

    url: str
    """The game's page on 0xinsider."""


class GameDict(TypedDict):
    object_: Literal["game"]
    event_slug: str
    game_id: NotRequired[str]
    sport: NotRequired[str]
    league: NotRequired[str]
    title: NotRequired[str]
    scheduled_at: NotRequired[RFC3339DateTime]
    status: GameStatusDict
    competitors: list[GameCompetitorDict]
    series_format: NotRequired[str]
    draw_offered: bool
    markets: list[GameMarketDict]
    freshness: GameFreshnessDict
    coverage: GameCoverageDict
    url: str
