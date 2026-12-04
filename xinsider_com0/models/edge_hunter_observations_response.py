from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .edge_hunter_funnel_report import EdgeHunterFunnelReport, EdgeHunterFunnelReportDict
from .edge_hunter_observation import EdgeHunterObservation, EdgeHunterObservationDict
from .edge_hunter_observation_coverage import EdgeHunterObservationCoverage, EdgeHunterObservationCoverageDict
from .edge_hunter_observation_degradation_reason import (
    EdgeHunterObservationDegradationReason,
    EdgeHunterObservationDegradationReasonDict,
)
from .edge_hunter_observation_departure import EdgeHunterObservationDeparture, EdgeHunterObservationDepartureDict
from .edge_hunter_selection_variant_kmgtju import EdgeHunterSelectionVariantKmgtju, EdgeHunterSelectionVariantKmgtjuDict
from .enums.admission import AdmissionOrStr
from .response_meta import ResponseMeta, ResponseMetaDict


class EdgeHunterObservationsResponse(SdkBaseModel):
    """Full Edge Hunter observations list envelope. Required degradation_reasons explains the source-generation verdict;
    required coverage distinguishes source input, intentional capacity exclusions, source emissions, incomplete holder
    scans, selection and the returned page. The view literal distinguishes advanced collections, including empty
    pages."""

    object_: Literal["list"] = Field(default="list", alias="object")
    view: Literal["observations"] = "observations"
    data: list[EdgeHunterObservation]
    has_more: bool
    next_cursor: str | None
    """Pass as cursor for the next page. Always sent; null on the last page."""

    snapshot_as_of: RFC3339DateTime
    """Completion time of the shared observation snapshot pinned by the cursor."""

    degraded: bool
    """True when an operational failure or unknown provider-board, holder, directional, reconciliation, or internal
    completeness state made this snapshot partial. This is snapshot-wide and can retain degradation that the funnel's
    one-terminal-per-input accounting cannot represent. Inspect degradation_reasons for every recorded source-generation
    cause and its nullable canonical sport attribution. Intentional bounds do not by themselves set this field:
    capacity_limited rows remain fully accounted in the funnel, and a holder scan the one-page read leaves incomplete
    counts in coverage.incomplete_holder_markets; board_upcoming_status=not_configured is not a failure."""

    degradation_reasons: list[EdgeHunterObservationDegradationReason]
    """Sorted, deduplicated causes from the canonical all-sports generation, unchanged by category, cohort or selectors;
    with admission=most_held_48h, from that selection's generation. Empty exactly when degraded is false.
    Capacity-limited input, the one-page holder bound (holder_scan_complete=false) and
    board_upcoming_status=not_configured do not by themselves add a reason."""

    coverage: EdgeHunterObservationCoverage
    """Measured coverage of the frozen canonical observation generation and this requested page. For sports and esports
    reads, the first four counts remain global through category, cohort and all selectors; with admission=most_held_48h
    they count that selection's generation, where every wider_holder candidate it did not take is capacity_limited. They
    are neither a census of all provider markets nor a count of successfully evaluated holders. Selected and returned
    counts describe the requested projection. An unmappable legacy category synthesizes a zero-work empty generation
    with all six counts zero and no degradation reasons; it does not read the all-sports cache."""

    funnel: EdgeHunterFunnelReport
    """Per-sport accountable funnel for the full observation snapshot, returned on every page."""

    meta: ResponseMeta
    selection: Optional[EdgeHunterSelectionVariantKmgtju] = UNSET
    """Normalized axes requested with a selector or category; omitted on an unselected default read."""

    admission: Optional[AdmissionOrStr] = UNSET
    """Echoes the opt-in admission rule a request named; omitted on a default read. When present, data, funnel,
    coverage, degraded and degradation_reasons describe that selection, not the default one."""

    departures: Optional[list[EdgeHunterObservationDeparture]] = UNSET
    """cohort=wider_holder only, for the default selection and for admission=most_held_48h: markets that had a
    wider_holder card in an earlier snapshot of the same selection, have none in this one, and have not kicked off.
    Newest departed_at first. An entry stays until the game_start_time it carries passes, and leaves as soon as the
    market has a card again; while it stays, its reason changes only while it reports an unfinished read or when
    view=signals starts or stops listing the market (see reason), and a later departure of the same market is a new
    entry. Filtered by the same category and selectors as data, and identical on every page of one snapshot. At most 336
    entries; when more are open, the oldest departures leave first. An empty array means no card of this selection is
    departed. Omitted on in_play and emerging_pile, and on a snapshot that could not establish its departures, never
    reported as an empty array. Tracking that restarts after its record is lost starts empty."""

    signals_as_of: OptionalNullable[RFC3339DateTime] = UNSET
    """The ranked_at of the view=signals snapshot whose listed markets this snapshot excluded from wider_holder as
    primary_slate_candidate. The refresh that computed this snapshot read it as it started, so it can be one refresh
    older than the view=signals snapshot a reader sees at the same moment. null when no view=signals snapshot could be
    read: that refresh excluded no market, and the funnel counts no primary_slate_candidate. Omitted on an unmappable
    legacy category, which reads no generation."""


class EdgeHunterObservationsResponseDict(TypedDict):
    object_: Literal["list"]
    view: Literal["observations"]
    data: list[EdgeHunterObservationDict]
    has_more: bool
    next_cursor: str | None
    snapshot_as_of: RFC3339DateTime
    degraded: bool
    degradation_reasons: list[EdgeHunterObservationDegradationReasonDict]
    coverage: EdgeHunterObservationCoverageDict
    funnel: EdgeHunterFunnelReportDict
    meta: ResponseMetaDict
    selection: NotRequired[EdgeHunterSelectionVariantKmgtjuDict]
    admission: NotRequired[AdmissionOrStr]
    departures: NotRequired[list[EdgeHunterObservationDepartureDict]]
    signals_as_of: NotRequired[RFC3339DateTime | None]
