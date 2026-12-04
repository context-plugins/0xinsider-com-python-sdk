from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pick_sports_team import PickSportsTeam, PickSportsTeamDict


class PickSportsContext(SdkBaseModel):
    """Provider-first sports context for a Pick of the Day market: team crests, league branding, and live score. Each
    team ``logo`` is a registered club crest or national flag as a same-origin path where one exists, and provider
    artwork otherwise."""

    league_name: str | None
    """League or competition display name (e.g. "Premier League")."""

    competition_label: Optional[str] = UNSET
    """Provider-owned event taxonomy from Gamma eventMetadata, joined in league · serie · tournament order with blanks
    and case-insensitive duplicates removed. A tennis qualifying match ends in ", Qualification", including an ATP
    Challenger qualifying match, which Gamma marks only in eventMetadata.tennisFixtureSource. Separate from league_name;
    omitted when the provider does not supply the metadata."""

    league_logo: str | None
    """League logo URL (provider-owned)."""

    yes_team: PickSportsTeam | None
    """The team mapped to the market's YES outcome, or the parent-event home/first team when event_matchup is true."""

    no_team: PickSportsTeam | None
    """The team mapped to the market's NO outcome, or the parent-event away/second team when event_matchup is true."""

    game_id: Optional[int] = UNSET
    """Provider game identifier (Polymarket Gamma gameId); omitted when the provider supplies none."""

    event_matchup: bool
    """Always present. True when the two teams are the parent-event match identity for a teamless binary leg (e.g. a
    draw, totals, or prop market), not the market's own outcomes."""

    event_subject_team: Optional[PickSportsTeam] = UNSET
    """Present only alongside event_matchup: the event team the binary leg is about (provider group_item_title matched
    to a matchup team, e.g. Belgium for "Will Belgium win?"), i.e. the winner on a Yes resolution. Omitted for teamless
    legs (draw, totals, prop)."""

    matchup_title: Optional[str] = UNSET
    """The two teams as a single whole-game label, joined "<home> – <away>" (en-dash) in provider display order (e.g.
    "Portugal – Uzbekistan"). Composed server-side from the provider team names (no title/slug parsing). Present when
    both teams resolve a name; omitted for single-subject, teamless, or non-two-team contexts."""


class PickSportsContextDict(TypedDict):
    league_name: str | None
    competition_label: NotRequired[str]
    league_logo: str | None
    yes_team: PickSportsTeamDict | None
    no_team: PickSportsTeamDict | None
    game_id: NotRequired[int]
    event_matchup: bool
    event_subject_team: NotRequired[PickSportsTeamDict]
    matchup_title: NotRequired[str]
