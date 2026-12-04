from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_trader_esports_game_record import StatusTraderEsportsGameRecordOrStr


class TraderEsportsGameRecord(SdkBaseModel):
    game: str
    """The game, by the same name every holder chip carries in category_win_rate_game: LoL, CS2, Dota 2, Valorant, Call
    of Duty, Honor of Kings, Mobile Legends: Bang Bang, Overwatch, Rainbow Six Siege, Rocket League or StarCraft II.
    Match a chip to this row by string equality."""

    series_slug: str
    """The Polymarket series slug the record is keyed on: league-of-legends, counter-strike, dota-2, valorant,
    call-of-duty, honor-of-kings, mobile-legends-bang-bang, overwatch, rainbow-six-siege, rocket-league or starcraft-2.
    The stable key; game is the label."""

    wins: int
    """Markets in this game the wallet closed with a profit."""

    decided: int
    """Markets in this game it closed with a profit or a loss. A subset of the parent Esports record's decided: the two
    are read from the same daily rebuild."""

    win_rate: float | None
    """wins / decided in [0,1], truncated to four decimals. Null when status is not_enough_data."""

    status: StatusTraderEsportsGameRecordOrStr
    """The same rule as the parent record: measured when decided cleared min_decided_for_win_rate, not_enough_data when
    the counts are real but the sample is under the floor. A chip on a market in this game shows this row's rate when it
    is measured and the Esports bucket's otherwise."""


class TraderEsportsGameRecordDict(TypedDict):
    game: str
    series_slug: str
    wins: int
    decided: int
    win_rate: float | None
    status: StatusTraderEsportsGameRecordOrStr
