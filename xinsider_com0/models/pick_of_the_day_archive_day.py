from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel
from .enums.sweep import SweepOrStr


class PickOfTheDayArchiveDay(SdkBaseModel):
    date: Date
    """The product day (YYYY-MM-DD)."""

    picks: int
    """Published picks on the day: wins + losses + void + pending."""

    wins: int
    """Picks on the day that resolved as a win, counted by the same pass as hit_rate.wins, so the day entries sum to the
    headline record."""

    losses: int
    """Picks on the day that resolved as a loss, counted by the same pass as hit_rate.losses."""

    void: int
    """Picks on the day that resolved void: the market settled with no winner, or the game was suspended or postponed
    and not completed within 72 hours of kickoff. A void is neither a win nor a loss and is not staked, so it enters no
    money figure."""

    pending: int
    """Picks on the day not yet resolved. A day whose picks are all pending is a real 0-0 day with pending > 0, not a
    missing record."""

    unit_score: Optional[float] = UNSET
    """Net units over the day's visible, valued, staked (win or loss) picks: the same population staked_usd runs over.
    Omitted when the day has not scored -- every pick still pending or void, or a price-gated current row -- which is
    not the same as a real 0.0 day."""

    unit_score_display: Optional[str] = UNSET
    """unit_score pre-formatted as signed units to two decimals (for example +1.24u or -2.00u), by the same formatter
    the per-pick unit_score_display and hit_rate.unit_score_display use. Present exactly when unit_score is; unit_score
    is the source value."""

    sweep: Optional[SweepOrStr] = UNSET
    """win when every decided pick on the day won, loss when every one lost, over at least three decided (win or loss)
    picks with nothing pending. Omitted for every other day. A void is not a result: it neither lifts a day over the
    floor nor spoils a sweep."""


class PickOfTheDayArchiveDayDict(TypedDict):
    date: Date
    picks: int
    wins: int
    losses: int
    void: int
    pending: int
    unit_score: NotRequired[float]
    unit_score_display: NotRequired[str]
    sweep: NotRequired[SweepOrStr]
