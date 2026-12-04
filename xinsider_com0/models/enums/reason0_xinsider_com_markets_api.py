from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason0XinsiderComMarketsApi(str, Enum):
    """Recorded producer cause. holder_scan_incomplete is retired and no longer emitted: the one-page holder read is an
    intentional bound, disclosed by each row's holder_scan_complete and by coverage.incomplete_holder_markets, and it
    does not degrade a generation. directional_unavailable can accompany an emitted wider_holder row; live_source_stale
    means provider live evidence exceeded its freshness bound. Other values identify reconciliation, applicable
    board-source or terminal failure evidence."""

    HOLDER_SCAN_INCOMPLETE = "holder_scan_incomplete"
    LIVE_SOURCE_STALE = "live_source_stale"
    DIRECTIONAL_UNAVAILABLE = "directional_unavailable"
    FUNNEL_UNRECONCILED = "funnel_unreconciled"
    BOARD_LIVE_UNAVAILABLE = "board_live_unavailable"
    BOARD_UPCOMING_UNAVAILABLE = "board_upcoming_unavailable"
    PROVIDER_UNAVAILABLE = "provider_unavailable"
    HOLDER_DEADLINE_UNAVAILABLE = "holder_deadline_unavailable"
    HOLDER_COMPUTATION_UNAVAILABLE = "holder_computation_unavailable"
    MISSING_STORED_MARKET = "missing_stored_market"
    PRICE_UNAVAILABLE = "price_unavailable"
    IN_PLAY_STALE_OBSERVED = "in_play_stale_observed"
    IN_PLAY_DIRECTIONAL_UNAVAILABLE = "in_play_directional_unavailable"
    INTERNAL_UNCLASSIFIED = "internal_unclassified"
    BOARD_SOURCE_UNAVAILABLE = "board_source_unavailable"
    BOARD_DEADLINE_UNAVAILABLE = "board_deadline_unavailable"

    __str__ = str.__str__


Reason0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Reason0XinsiderComMarketsApi | str, open_enum_validator(Reason0XinsiderComMarketsApi)
]
