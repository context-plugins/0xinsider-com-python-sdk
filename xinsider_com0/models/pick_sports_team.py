from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.score_format import ScoreFormatOrStr
from .enums.tour import TourOrStr
from .score_cell import ScoreCell, ScoreCellDict
from .tennis_ranking import TennisRanking, TennisRankingDict


class PickSportsTeam(SdkBaseModel):
    """A single sports team or competitor in a Pick of the Day market's sports context. Identity and score fields are
    provider-owned and nullable. The structured score fields (``sets``, ``format``, ``sets_won``) and the tennis fields
    (``headshot``, ``headshot_revision``, ``tour``) are backend-owned and are OMITTED rather than null when they do not
    apply, so a consumer must treat an absent key and a null the same way."""

    label: str | None
    """Team display label as it appears on the market outcome (e.g. "Portugal")."""

    short_label: str | None
    """Abbreviated team label (e.g. "POR")."""

    full_name: str | None
    """The name to show for this team or competitor, the same on every surface (e.g. "UCF Knights", "Oklahoma City
    Thunder", "Portugal"). ``label`` keeps the market outcome's own spelling."""

    provider_id: int | None
    """Provider team identifier (Polymarket /teams id)."""

    logo: str | None
    """Team crest or flag URL. Official NFL (32), WNBA (15), NBA (30), NHL (32), and MLB (30) club crests use
    same-origin relative paths (``/api/sports/team-logos/{league}/{abbr}.svg?v=<content hash>``); resolve relative URLs
    against the API origin. Vendored soccer club crests use the same path with ``.png``. National teams in the
    registered national-team competitions use the same path with ``.svg``: the official national flag, drawn whole at
    its own aspect. Other teams use provider artwork, including country flags for tennis players. Novelty rows, and
    national-team rows that are not exactly one country, retain provider artwork."""

    logo_mark_dark: bool
    """True when artwork measurements show that the team mark needs a light plate on a dark background. Vendored crest
    verdicts are tied to the exact asset bytes; provider artwork is measured by the teams sync. Always sent; false when
    no current measurement marks the logo dark."""

    color: str | None
    """Team brand color as a hex string (provider-owned)."""

    record: str | None
    """Win-loss record as a display string (e.g. "12-4")."""

    score: str | None
    """Live or final score as a display string when the game is in play or settled."""

    headshot: Optional[str] = UNSET
    """Tennis player headshot URL, served same-origin. Present only for a tennis competitor the headshot resolver
    matched; absent for team sports and for unmatched players, where ``logo`` stays the fallback."""

    tour: Optional[TourOrStr] = UNSET
    """Tennis tour this competitor belongs to. Present for every tennis entry whether or not ``headshot`` resolved, so a
    consumer can tell a tennis player with no photo from a non-tennis team. Absent for every other sport. Only ``atp``
    and ``wta`` name a gender; the ITF World Tennis Tour runs men's and women's events and the provider does not say
    which, so ``itf`` means tennis with gender unknown."""

    sets: Optional[list[ScoreCell]] = UNSET
    """Per-set score cells for this side, in set order. Backend-owned: render these rather than parsing ``score``.
    Omitted entirely when the provider score is not a structured multi-set match or could not be parsed, so an absent
    array and an empty one carry the same meaning."""

    format: Optional[ScoreFormatOrStr] = UNSET
    """Shape the provider score string was parsed into. ``two_side`` is one aggregate per side (basketball ``105-98``),
    ``multi_set`` is per-set columns (tennis ``6-7(5-7), 6-0, 1-0``), ``esports_series`` is a maps/sets/format triplet
    (``000-000|2-0|Bo3``). Omitted when the score could not be parsed."""

    sets_won: Optional[int] = UNSET
    """Completed sets won by this side. Present only when both sides expose the same set columns, so a partially parsed
    scoreline reports no tally rather than a misleading one."""

    headshot_revision: Optional[int] = UNSET
    """Optional monotonic photo revision for this tennis player, independent of the sports score revision. Legacy stored
    photos start at zero. Successful new or changed image bytes advance it; source checks and attribution changes do
    not. Compare only for the same tour and provider_id: a higher revision replaces the portrait, an equal revision may
    fill a missing portrait, and a lower revision must not replace a newer one. Absent when no photo resolved."""

    ranking: Optional[TennisRanking] = UNSET
    """Optional latest retrieved ATP/WTA singles rank for this player. Absent for unranked, ambiguous, doubles, expired,
    or unavailable identities. This is not rank at match time."""


class PickSportsTeamDict(TypedDict):
    label: str | None
    short_label: str | None
    full_name: str | None
    provider_id: int | None
    logo: str | None
    logo_mark_dark: bool
    color: str | None
    record: str | None
    score: str | None
    headshot: NotRequired[str]
    tour: NotRequired[TourOrStr]
    sets: NotRequired[list[ScoreCellDict]]
    format: NotRequired[ScoreFormatOrStr]
    sets_won: NotRequired[int]
    headshot_revision: NotRequired[int]
    ranking: NotRequired[TennisRankingDict]
