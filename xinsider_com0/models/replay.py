from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expand import ExpandOrStr
from .filters import Filters, FiltersDict


class Replay(SdkBaseModel):
    from_cursor: str
    """The request cursor in canonical form (an id-only cursor is re-encoded), or the zero position when omitted."""

    to_cursor: str
    """Identical to next_cursor. After a full page, the cursor of the last event; after a page that is not full, the
    commit horizon itself, since every row below it, matching or not, has been examined. An empty page therefore still
    advances."""

    from_sequence: int
    """whale_alerts.id component of the request cursor (0 when omitted)."""

    to_sequence: int
    """whale_alerts.id of the last event on this page, or from_sequence when the page is empty. Can sit below the
    position next_cursor encodes after a page that is not full."""

    ordering: Literal["commit_visibility_then_id_asc"] = "commit_visibility_then_id_asc"
    """Events are ordered by the position at which their write became visible (whale_alerts.inserted_xid), then by
    whale_alerts.id, and a page is bounded by the oldest write transaction still open when it was read. Before
    2026-09-22 this read whale_alerts_id_asc; that order could skip a late-committing lower id (#16180)."""

    pending_beyond_horizon: bool
    """True when committed whale-trade rows newer than this page's commit-visibility horizon exist. They are held until
    every older write transaction has finished and are served on a later request, so a caught_up page with this true is
    not the end of the stream: poll again. A long open write transaction on the database (a single-transaction backfill)
    is what keeps this true for more than a few seconds."""

    filters: Optional[Filters] = UNSET
    """The effective filter set this page ran with and next_cursor is bound to. Absent on an unfiltered walk."""

    expand: list[ExpandOrStr]
    """The expansions applied to every event on this page; empty when none."""


class ReplayDict(TypedDict):
    from_cursor: str
    to_cursor: str
    from_sequence: int
    to_sequence: int
    ordering: Literal["commit_visibility_then_id_asc"]
    pending_beyond_horizon: bool
    filters: NotRequired[FiltersDict]
    expand: list[ExpandOrStr]
