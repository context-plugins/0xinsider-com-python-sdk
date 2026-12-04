from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProofPendingPickSlot(SdkBaseModel):
    """One PUBLISHED same-day pick whose holder proof is not readable yet: its stable slot rank, the release and kickoff
    instants, and the instant before which a retry cannot succeed. Every item in ``picks`` carries its full required
    shape, so a pick that cannot meet it is listed here instead of being served with missing fields or a synthetic
    zero."""

    pick_rank: int
    """Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling."""

    release_at: RFC3339DateTime
    """The pick's stored release instant."""

    kickoff: Optional[RFC3339DateTime] = UNSET
    """The backed game's frozen kickoff instant; absent for a legacy row without one."""

    retry_at: RFC3339DateTime
    """Recommended next read: 30 seconds ahead while pre-game proof is warming, one hour ahead for a post-kickoff
    pending legacy row that only settlement can make readable. Schedule against it instead of polling."""

    pick_id: str
    """Stable pick row identity as decimal text. Never use a quality rank as identity."""

    publication_order: int
    """Compatibility release slot. No quality claim; historic scheduling order is retained."""

    is_free_selection: bool
    """Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    original free slot."""

    supersedes_pick_id: str | None
    """Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    existing V1 clients keep parsing. Identify a pick by pick_id."""


class ProofPendingPickSlotDict(TypedDict):
    pick_rank: int
    release_at: RFC3339DateTime
    kickoff: NotRequired[RFC3339DateTime]
    retry_at: RFC3339DateTime
    pick_id: str
    publication_order: int
    is_free_selection: bool
    supersedes_pick_id: str | None
