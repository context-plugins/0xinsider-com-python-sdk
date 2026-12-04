from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ScheduledPickSlot(SdkBaseModel):
    """An entitled same-day slot with a future scheduled release: stable identity and backend-owned release/kickoff
    instants. It leaves this list at its release instant; an unpublished slot is never a delayed recommendation. No
    matchup, category, platform, side, price, or holder fields appear before release. Unauthorized scheduled ranks
    appear only in locked_picks."""

    pick_rank: int
    """Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling."""

    release_at: RFC3339DateTime
    """The slot's future release instant. Remove this preview at that instant and read again for published picks; a
    scheduled slot does not guarantee publication."""

    kickoff: RFC3339DateTime
    """The backed game's current kickoff instant."""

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


class ScheduledPickSlotDict(TypedDict):
    pick_rank: int
    release_at: RFC3339DateTime
    kickoff: RFC3339DateTime
    pick_id: str
    publication_order: int
    is_free_selection: bool
    supersedes_pick_id: str | None
