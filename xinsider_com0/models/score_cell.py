from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScoreCell(SdkBaseModel):
    """One side's score in a single set. The verbatim provider text stays on the team's ``score`` string; this is the
    parsed form."""

    games: int
    """Games won in this set."""

    tiebreak: Optional[int] = UNSET
    """Tiebreak points won in this set. Omitted when the set had no tiebreak; absence and zero are different."""


class ScoreCellDict(TypedDict):
    games: int
    tiebreak: NotRequired[int]
