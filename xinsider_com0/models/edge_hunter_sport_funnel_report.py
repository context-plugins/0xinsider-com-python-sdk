from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.board_upcoming_status import BoardUpcomingStatusOrStr
from .enums.board_upcoming_unavailable_scope import BoardUpcomingUnavailableScopeOrStr
from .enums.sport import SportOrStr


class EdgeHunterSportFunnelReport(SdkBaseModel):
    """Independent sports-board supply plus stored-universe terminal accounting for one canonical sport."""

    sport: SportOrStr
    board_input: int
    """Unique condition ids independently visible on the provider-first sports board."""

    board_live_available: bool
    """Whether the always-applicable live-board source completed as available. False can mean a completed source failure
    (board_source_unavailable) or live-board work missing an internal configured-scope deadline or the outer fair-wave
    deadline (board_deadline_unavailable); inspect terminals to distinguish them."""

    board_upcoming_configured: bool
    """Whether a provider-backed upcoming-board source is configured and applicable for this sport. False means not
    applicable, not provider failure."""

    board_upcoming_available: bool
    """Whether every configured upcoming-board scope completed as available. False with board_upcoming_configured=false
    means not applicable. When board_upcoming_configured is true and this flag is false, read board_upcoming_status for
    the cause (unknown means no cause was recorded, which no computed snapshot reports): the board_source_unavailable
    and board_deadline_unavailable terminals are assigned only to already-started rows (the live half) and are
    structurally 0 for the upcoming source, so they never explain this flag."""

    board_upcoming_status: BoardUpcomingStatusOrStr
    """Why the upcoming-board source is (un)available. Board supply is one canonical-sport union: the bare category owns
    live truth and every configured composed league scope contributes upcoming rows; folded leagues without a configured
    board (currently NCAAB and CFL) are not in the upcoming union. available: every configured scope completed
    truthfully (a successful empty schedule still counts). capacity_limited: provider pagination or a configured
    upcoming cache published an intentionally bounded complete-event prefix; those rows are excluded from
    diagnostic-universe input and must not be treated as a complete upcoming universe. Cache-bound prefixes are limited
    to an exact 5,000,000-byte final envelope. source_unavailable: composition failed before a truthful union; resolved
    scope readers turn half failures into cold_unavailable, so fresh producers are whole-union identity reconciliation
    or a registry contract failure and carry zero rows. cold_unavailable: every scope completed but at least one
    reported its upcoming half unavailable because no servable entry was inside the stale-serve bound and the background
    warm did not land in time; it is not by itself proof of a provider outage. deadline_unavailable: an internal
    configured-scope deadline or the outer bounded fair wave expired. An internal deadline may retain healthy
    bare-category or sibling-scope rows; the outer wave records zero rows. These upcoming fields do not describe league
    live-membership availability. If the bare-category live scope fails, all live rows are dropped even when a league
    scope completed, because the bare category is the sole live-truth owner. not_configured: no upcoming scope applies
    to the sport. unknown: no cause was recorded; every computed snapshot reports a concrete status, so none reads
    unknown. board_upcoming_available is exactly board_upcoming_status == available."""

    board_upcoming_unavailable_scopes: list[BoardUpcomingUnavailableScopeOrStr]
    """Configured upcoming scopes that did not complete as available. Values are category, a provider league tag slug
    (nfl, cfb, nba, wnba, euroleague-basketball, nhl, mls, valorant, league-of-legends, counter-strike-2, or dota-2),
    registry when the compiled scope/projection contract drifted, union when cross-scope identity reconciliation failed,
    or wave when the outer fair-wave deadline expired before scope-level evidence returned. Empty means no unavailable
    upcoming scope was identified; this includes healthy/not-configured rows and a legacy cached row. Observation league
    scopes are upcoming-only and perform no live-membership read."""

    input: int
    """Stored-universe rows plus provider-board rows missing from storage."""

    terminals: dict[str, int]
    """Sparse counts over the closed 25-value terminal vocabulary: outside_horizon, resolved, provider_closed,
    provider_excluded, invalid_market, missing_token, missing_stored_market, not_provider_live,
    board_source_unavailable, board_deadline_unavailable, primary_slate_candidate, zero_indexed_holder_research,
    capacity_limited, provider_unavailable, holder_deadline_unavailable, holder_computation_unavailable,
    holder_scan_incomplete, no_current_graded_holder, split_holder_pile, price_unavailable, wider_holder_emitted,
    in_play_emitted, in_play_stale_observed, in_play_directional_unavailable, or internal_unclassified.
    primary_slate_candidate means the view=signals snapshot named by signals_as_of lists the market at its widest
    selection (horizon_hours=48, min_grade=B, no selector), so it is not a wider_holder candidate; when no view=signals
    snapshot could be read (signals_as_of null), no market takes it. capacity_limited is intentional bounded
    provider-work admission, is fully accounted here, and does not itself set degraded=true. board_source_unavailable
    means a completed board source was unavailable; board_deadline_unavailable means live-board work missed either an
    internal configured-scope deadline or the outer fair-wave deadline; provider_unavailable means a holder read sent to
    the provider failed and the market had no reusable holder page; holder_deadline_unavailable means holder
    cache/provider work missed the absolute request deadline, or local capacity never sent the holder read, and the
    market had no reusable holder page; holder_computation_unavailable means post-holder provider or DB-backed
    price/metadata evaluation was unavailable."""

    terminal_total: int
    """Sum of every sparse terminal count."""

    reconciled: bool
    """True exactly when input equals terminal_total."""


class EdgeHunterSportFunnelReportDict(TypedDict):
    sport: SportOrStr
    board_input: int
    board_live_available: bool
    board_upcoming_configured: bool
    board_upcoming_available: bool
    board_upcoming_status: BoardUpcomingStatusOrStr
    board_upcoming_unavailable_scopes: list[BoardUpcomingUnavailableScopeOrStr]
    input: int
    terminals: dict[str, int]
    terminal_total: int
    reconciled: bool
