from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EdgeHunterObservationTerminalReasonEdgeHunterObservationDeparture(str, Enum):
    """Why the market has no card: its terminal in this selection's funnel in the snapshot it left, and while that
    terminal reports a read that did not finish (holder_deadline_unavailable, provider_unavailable,
    holder_computation_unavailable, internal_unclassified), the terminal of each later snapshot until one answers; an
    answered reason stays, except as view=signals starts or stops listing the market. primary_slate_candidate:
    view=signals lists the market. While the entry stays, a later snapshot that read view=signals and no longer excludes
    the market replaces it with that snapshot's terminal, one that excludes the market replaces any other reason with
    it, and one with signals_as_of null leaves it as it is. capacity_limited: it lost its evaluation place without
    another outcome. missing_stored_market: the market was no longer in the stored market universe. Any other value
    means what it means in the funnel, for example split_holder_pile, no_current_graded_holder or resolved."""

    OUTSIDE_HORIZON = "outside_horizon"
    RESOLVED = "resolved"
    PROVIDER_CLOSED = "provider_closed"
    PROVIDER_EXCLUDED = "provider_excluded"
    INVALID_MARKET = "invalid_market"
    MISSING_TOKEN = "missing_token"
    MISSING_STORED_MARKET = "missing_stored_market"
    NOT_PROVIDER_LIVE = "not_provider_live"
    BOARD_SOURCE_UNAVAILABLE = "board_source_unavailable"
    BOARD_DEADLINE_UNAVAILABLE = "board_deadline_unavailable"
    PRIMARY_SLATE_CANDIDATE = "primary_slate_candidate"
    ZERO_INDEXED_HOLDER_RESEARCH = "zero_indexed_holder_research"
    CAPACITY_LIMITED = "capacity_limited"
    PROVIDER_UNAVAILABLE = "provider_unavailable"
    HOLDER_DEADLINE_UNAVAILABLE = "holder_deadline_unavailable"
    HOLDER_COMPUTATION_UNAVAILABLE = "holder_computation_unavailable"
    HOLDER_SCAN_INCOMPLETE = "holder_scan_incomplete"
    NO_CURRENT_GRADED_HOLDER = "no_current_graded_holder"
    SPLIT_HOLDER_PILE = "split_holder_pile"
    PRICE_UNAVAILABLE = "price_unavailable"
    WIDER_HOLDER_EMITTED = "wider_holder_emitted"
    IN_PLAY_EMITTED = "in_play_emitted"
    IN_PLAY_STALE_OBSERVED = "in_play_stale_observed"
    IN_PLAY_DIRECTIONAL_UNAVAILABLE = "in_play_directional_unavailable"
    INTERNAL_UNCLASSIFIED = "internal_unclassified"

    __str__ = str.__str__


EdgeHunterObservationTerminalReasonEdgeHunterObservationDepartureOrStr: TypeAlias = Annotated[
    EdgeHunterObservationTerminalReasonEdgeHunterObservationDeparture | str,
    open_enum_validator(EdgeHunterObservationTerminalReasonEdgeHunterObservationDeparture),
]
