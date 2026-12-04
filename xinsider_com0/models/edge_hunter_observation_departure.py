from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.admitted_by_edge_hunter_observation_departure import AdmittedByEdgeHunterObservationDepartureOrStr
from .enums.category_edge_hunter_observation_departure import CategoryEdgeHunterObservationDepartureOrStr
from .enums.edge_hunter_observation_terminal_reason_edge_hunter_observation_departure import (
    EdgeHunterObservationTerminalReasonEdgeHunterObservationDepartureOrStr,
)


class EdgeHunterObservationDeparture(SdkBaseModel):
    """A market whose wider_holder card left this selection before kickoff, with why it left."""

    condition_id: str
    """Raw Polymarket condition id."""

    event_slug: str | None
    category: CategoryEdgeHunterObservationDepartureOrStr
    """Canonical sport bucket the departed card carried."""

    admitted_by: AdmittedByEdgeHunterObservationDepartureOrStr
    """The departed card's admitted_by: most_held_48h on an admission=most_held_48h response."""

    game_start_time: RFC3339DateTime
    """Kickoff the departed card carried, in UTC. The entry leaves the list once it passes."""

    last_observed_at: RFC3339DateTime
    """The departed card's observed_at: when its last evaluation finished."""

    departed_at: RFC3339DateTime
    """snapshot_as_of of the first snapshot of this selection without the card."""

    reason: EdgeHunterObservationTerminalReasonEdgeHunterObservationDepartureOrStr
    """Why the market has no card: its terminal in this selection's funnel in the snapshot it left, and while that
    terminal reports a read that did not finish (holder_deadline_unavailable, provider_unavailable,
    holder_computation_unavailable, internal_unclassified), the terminal of each later snapshot until one answers; an
    answered reason stays, except as view=signals starts or stops listing the market. primary_slate_candidate:
    view=signals lists the market. While the entry stays, a later snapshot that read view=signals and no longer excludes
    the market replaces it with that snapshot's terminal, one that excludes the market replaces any other reason with
    it, and one with signals_as_of null leaves it as it is. capacity_limited: it lost its evaluation place without
    another outcome. missing_stored_market: the market was no longer in the stored market universe. Any other value
    means what it means in the funnel, for example split_holder_pile, no_current_graded_holder or resolved."""


class EdgeHunterObservationDepartureDict(TypedDict):
    condition_id: str
    event_slug: str | None
    category: CategoryEdgeHunterObservationDepartureOrStr
    admitted_by: AdmittedByEdgeHunterObservationDepartureOrStr
    game_start_time: RFC3339DateTime
    last_observed_at: RFC3339DateTime
    departed_at: RFC3339DateTime
    reason: EdgeHunterObservationTerminalReasonEdgeHunterObservationDepartureOrStr
