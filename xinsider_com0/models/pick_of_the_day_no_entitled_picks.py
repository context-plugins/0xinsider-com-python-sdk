from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, SdkBaseModel
from .locked_pick import LockedPick, LockedPickDict
from .pick_of_the_day import PickOfTheDay, PickOfTheDayDict
from .proof_pending_pick_slot import ProofPendingPickSlot, ProofPendingPickSlotDict
from .scheduled_pick_slot import ScheduledPickSlot, ScheduledPickSlotDict


class PickOfTheDayNoEntitledPicks(SdkBaseModel):
    """A successful current-day entitlement response when only unauthorized ranks have published. It carries an empty
    pick set, identity-free locked ranks and an upgrade message. Selection IDs, game identity, prices and unauthorized
    clocks are absent. Any scheduled or proof-pending rows are entitled rows."""

    state: Literal["none"] = "none"
    """Only locked ranks are published for this account."""

    pick_date: Date
    """Current product date in America/New_York (YYYY-MM-DD)."""

    picks: list[PickOfTheDay]
    """Empty: no entitled proof-readable picks are returned."""

    pick_count: Literal[0] = 0
    """Zero entitled proof-readable picks."""

    locked_picks: list[LockedPick]
    """Unauthorized unresolved published or scheduled ranks. Contains no game, provider identity, price, or identifying
    clock. Pro may upgrade to Max to open these ranks."""

    message: str
    """Actionable status, including Upgrade to Max when only locked ranks are published."""

    scheduled_picks: Optional[list[ScheduledPickSlot]] = UNSET
    """Rank-ordered entitled selections that have not released. Every row retains release_at and kickoff; unauthorized
    scheduled ranks appear only in identity-free locked_picks."""

    proof_pending_picks: Optional[list[ProofPendingPickSlot]] = UNSET
    """Entitled published picks whose holder proof is unreadable, ordered by rank. Unauthorized ranks appear only in
    locked_picks and cannot trigger proof warming. Read retry_at for the next read."""

    supersedes_pick_id: str | None
    """Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    existing V1 clients keep parsing. Identify a pick by pick_id."""


class PickOfTheDayNoEntitledPicksDict(TypedDict):
    state: Literal["none"]
    pick_date: Date
    picks: list[PickOfTheDayDict]
    pick_count: Literal[0]
    locked_picks: list[LockedPickDict]
    message: str
    scheduled_picks: NotRequired[list[ScheduledPickSlotDict]]
    proof_pending_picks: NotRequired[list[ProofPendingPickSlotDict]]
    supersedes_pick_id: str | None
