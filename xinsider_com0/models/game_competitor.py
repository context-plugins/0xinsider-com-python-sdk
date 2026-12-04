from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GameCompetitor(SdkBaseModel):
    """One side of the game."""

    name: str
    """The competitor's name as the provider gives it."""

    provider_id: Optional[str] = UNSET
    """The provider's league-scoped competitor id, as a string. Omitted when the provider has not identified this side;
    coverage.competitors then reads labels."""

    logo: Optional[str] = UNSET
    """Provider crest or logo URL. Omitted when there is none."""

    score: Optional[str] = UNSET
    """The provider's score for this side, verbatim. A string because the provider sends one: a set score, a map score
    and a run total are not all integers. Omitted when no live-score frame carries a score."""

    record: Optional[str] = UNSET
    """The provider's season record for this side, for example 12-4. Omitted when the provider sent none."""


class GameCompetitorDict(TypedDict):
    name: str
    provider_id: NotRequired[str]
    logo: NotRequired[str]
    score: NotRequired[str]
    record: NotRequired[str]
