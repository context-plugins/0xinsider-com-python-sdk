from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State0XinsiderComGamesApi(str, Enum):
    """scheduled: kickoff is ahead or the provider still calls it scheduled. live: the provider reports it in play.
    paused: halftime or a provider-reported break. ended: the provider reported a final, an award or a forfeit.
    postponed, cancelled, suspended, delayed: the provider's own verdict, kept distinct. A tennis match that the
    provider still lists in play, with no live score feed and no change of period or score for 3 hours, also reads
    suspended. unknown: no provider state reached this read. A kickoff in the past is never read as live on its own."""

    SCHEDULED = "scheduled"
    LIVE = "live"
    PAUSED = "paused"
    ENDED = "ended"
    POSTPONED = "postponed"
    CANCELLED = "cancelled"
    SUSPENDED = "suspended"
    DELAYED = "delayed"
    UNKNOWN = "unknown"

    __str__ = str.__str__


State0XinsiderComGamesApiOrStr: TypeAlias = Annotated[
    State0XinsiderComGamesApi | str, open_enum_validator(State0XinsiderComGamesApi)
]
