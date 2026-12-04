from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EdgeHunterObservationTerminalReason(str, Enum):
    """Closed 25-value terminal-reason vocabulary for the accountable Edge Hunter observation funnel. capacity_limited
    is intentional bounded provider-work admission and does not itself set the snapshot degraded.
    board_source_unavailable is a completed board-source failure; board_deadline_unavailable means live-board work
    missed either an internal configured-scope deadline or the outer fair-wave deadline; both classify only
    already-started rows, so for the upcoming source read funnel.sports[].board_upcoming_status instead;
    provider_unavailable is reserved for a holder read sent to the provider that failed, with no reusable holder page;
    holder_deadline_unavailable is holder cache/provider absolute-deadline exhaustion or a holder read local capacity
    never sent, with no reusable holder page."""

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


EdgeHunterObservationTerminalReasonOrStr: TypeAlias = Annotated[
    EdgeHunterObservationTerminalReason | str, open_enum_validator(EdgeHunterObservationTerminalReason)
]
