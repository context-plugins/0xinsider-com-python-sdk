from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_status import MatchStatusOrStr
from .enums.state0_xinsider_com_games_api import State0XinsiderComGamesApiOrStr


class GameStatus(SdkBaseModel):
    """Where the game is in its own life, as the provider reports it. A postponement, a cancellation and a suspension
    each keep their own state, so a client can tell a game that will be played later from one that never will be."""

    state: State0XinsiderComGamesApiOrStr
    """scheduled: kickoff is ahead or the provider still calls it scheduled. live: the provider reports it in play.
    paused: halftime or a provider-reported break. ended: the provider reported a final, an award or a forfeit.
    postponed, cancelled, suspended, delayed: the provider's own verdict, kept distinct. A tennis match that the
    provider still lists in play, with no live score feed and no change of period or score for 3 hours, also reads
    suspended. unknown: no provider state reached this read. A kickoff in the past is never read as live on its own."""

    match_status: Optional[MatchStatusOrStr] = UNSET
    """The provider status folded onto one vocabulary across leagues. unknown means the provider sent a value this API
    has no meaning for; provider_status keeps that value verbatim. Omitted when no live-score frame carries a status."""

    provider_status: Optional[str] = UNSET
    """The provider's status string, verbatim. Omitted when the provider sent none."""

    period: Optional[str] = UNSET
    """The provider's period label, for example Q3, End Q2 or T5. Omitted when the provider sent none."""

    clock: Optional[str] = UNSET
    """The game clock as the provider spells it, never reformatted. Omitted when the provider sent none."""

    live: Optional[bool] = UNSET
    """Whether the game is in play. It is the provider's own in-play flag, except that three cases read false: a game
    the provider reports suspended (period SUS), a game rescheduled to a later kickoff, and a tennis match that the
    provider still lists in play with no live score feed and no change of period or score for 3 hours. Omitted when no
    live-score frame exists, which is not the same as false."""

    ended: bool
    """Whether the game is over. Always present."""


class GameStatusDict(TypedDict):
    state: State0XinsiderComGamesApiOrStr
    match_status: NotRequired[MatchStatusOrStr]
    provider_status: NotRequired[str]
    period: NotRequired[str]
    clock: NotRequired[str]
    live: NotRequired[bool]
    ended: bool
