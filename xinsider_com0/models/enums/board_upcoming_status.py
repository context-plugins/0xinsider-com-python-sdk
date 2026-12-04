from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BoardUpcomingStatus(str, Enum):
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

    UNKNOWN = "unknown"
    NOT_CONFIGURED = "not_configured"
    AVAILABLE = "available"
    CAPACITY_LIMITED = "capacity_limited"
    SOURCE_UNAVAILABLE = "source_unavailable"
    COLD_UNAVAILABLE = "cold_unavailable"
    DEADLINE_UNAVAILABLE = "deadline_unavailable"

    __str__ = str.__str__


BoardUpcomingStatusOrStr: TypeAlias = Annotated[BoardUpcomingStatus | str, open_enum_validator(BoardUpcomingStatus)]
