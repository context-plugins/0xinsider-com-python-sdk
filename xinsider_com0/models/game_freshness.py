from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source0_xinsider_com_games_api import Source0XinsiderComGamesApiOrStr
from .enums.source_availability import SourceAvailabilityOrStr
from .enums.source_freshness import SourceFreshnessOrStr
from .enums.source_status import SourceStatusOrStr


class GameFreshness(SdkBaseModel):
    """How current this game's facts are. Independent per source: the board half that produced the game, and the
    live-score frame that produced its scores."""

    source: Source0XinsiderComGamesApiOrStr
    """Which board half produced this game."""

    source_status: SourceStatusOrStr
    """Whether that half returned a truthful source body for this read."""

    source_availability: SourceAvailabilityOrStr
    """Whether that half had a source body at all. not_applicable means the sport has no configured source for that
    half."""

    source_freshness: SourceFreshnessOrStr
    """Freshness of the cached source body, never inferred from the response clock or the row count."""

    source_observed_at: Optional[RFC3339DateTime] = UNSET
    """The source body's data vintage. Omitted when the read has no vintage anchor, which is not age zero."""

    source_age_seconds: Optional[int] = UNSET
    """Age of source_observed_at in seconds, capped at 600. Omitted past the cap or with no anchor."""

    delayed: bool
    """Whether a reader should be told these rows are behind. This applies the half's own servable-age bar (15 s live,
    120 s upcoming), which is not the same as source_freshness: a live board whose scores are seconds old reads stale
    for about half of every publish cycle and is not delayed."""

    scores_observed_at: Optional[RFC3339DateTime] = UNSET
    """When this game's live-score frame was observed. Omitted when there is no frame."""

    scores_source_at: Optional[RFC3339DateTime] = UNSET
    """The provider's own frame clock. Omitted when the frame carries none."""


class GameFreshnessDict(TypedDict):
    source: Source0XinsiderComGamesApiOrStr
    source_status: SourceStatusOrStr
    source_availability: SourceAvailabilityOrStr
    source_freshness: SourceFreshnessOrStr
    source_observed_at: NotRequired[RFC3339DateTime]
    source_age_seconds: NotRequired[int]
    delayed: bool
    scores_observed_at: NotRequired[RFC3339DateTime]
    scores_source_at: NotRequired[RFC3339DateTime]
