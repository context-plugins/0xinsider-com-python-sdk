from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_trader_category_record import StatusTraderCategoryRecordOrStr
from .trader_esports_game_record import TraderEsportsGameRecord, TraderEsportsGameRecordDict


class TraderCategoryRecord(SdkBaseModel):
    category: str
    """Canonical category bucket, for example Soccer, Esports, Tennis. Esports is one bucket, and the Esports record
    carries its per-game records in games."""

    wins: int
    """Markets in this category the wallet closed with a profit."""

    decided: int
    """Markets it closed with a profit or a loss. A market that resolved at exactly zero P&L is in neither count, so
    this is not the wallet's market count in the category."""

    win_rate: float | None
    """wins / decided in [0,1], truncated to four decimals. Null when status is not_enough_data."""

    status: StatusTraderCategoryRecordOrStr
    """measured: decided cleared min_decided_for_win_rate and win_rate carries the rate. not_enough_data: the counts are
    real but the sample is under the floor, so no percent is published. A failed read is an error response, never a
    status value."""

    games: Optional[list[TraderEsportsGameRecord]] = UNSET
    """The wallet's record per esports title, busiest first. Present only on the Esports record, and only when the
    wallet has a settled market in at least one title; absent on every other category and on an Esports record whose
    markets are all in series that are not games (skin-price indices, streamer props) or carry no series. Absent means
    no per-game record, the same rule as an absent category. Each entry's decided is a subset of the Esports record's,
    read in the same statement from the same daily rebuild."""


class TraderCategoryRecordDict(TypedDict):
    category: str
    wins: int
    decided: int
    win_rate: float | None
    status: StatusTraderCategoryRecordOrStr
    games: NotRequired[list[TraderEsportsGameRecordDict]]
