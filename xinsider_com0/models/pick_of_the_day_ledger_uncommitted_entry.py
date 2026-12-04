from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.outcome_pick_of_the_day_ledger_uncommitted_entry import OutcomePickOfTheDayLedgerUncommittedEntryOrStr
from .enums.withdrawal_reason import WithdrawalReasonOrStr
from .pick_of_the_day_uncommitted_payload import PickOfTheDayUncommittedPayload, PickOfTheDayUncommittedPayloadDict


class PickOfTheDayLedgerUncommittedEntry(SdkBaseModel):
    """A pick without a commitment, retained so the record cannot omit unprovable entries. Unresolved entries omit game
    identity; once resolved, matchup, category and payload become public. Existing opened canonical payload bytes and
    hashes are unchanged."""

    state: Literal["uncommitted"] = "uncommitted"
    pick_date: Date
    """ET product day the pick belongs to (YYYY-MM-DD)."""

    pick_rank: int
    """Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling."""

    pre_commitment: Literal[True] = True
    """Always true: this pick has no commitment and never will."""

    outcome: OutcomePickOfTheDayLedgerUncommittedEntryOrStr
    """How the pick settled, or pending."""

    withdrawal_reason: OptionalNullable[WithdrawalReasonOrStr] = UNSET
    """Omitted while the pick is pending; once it settles, why the site withdrew it from its track record, or null when
    the pick counts. provider_game_cancelled: Polymarket marked the game Cancelled while the pick was pending.
    published_after_kickoff: the pick was published at or after its game started, including a suspended match that
    resumed later, so it was never a pre-game pick; this can be set after the pick settled. A withdrawn pick stays here
    with its real outcome, but the site's record leaves it out of every count and money figure."""

    matchup: Optional[str] = UNSET
    """Frozen matchup, for a reader."""

    category: Optional[str] = UNSET
    """Frozen canonical sport bucket (for example Basketball or MMA), not the exact public league identity; the archive
    owns that."""

    resolved_at: RFC3339DateTime | None
    """When outcome was LAST written to a settled value, or null when that instant is unknown. It moves with a corrected
    market re-mapping an already-settled pick, while commitment_hash stays untouched -- which is how a mirror that keeps
    history sees a correction."""

    payload: PickOfTheDayUncommittedPayload | None
    """The pick's market, side and price once it has settled; null while it is pending, and null for a settled pick
    whose stored row lacks one of these columns. Not hashed: nothing was committed over these values, which is what
    pre_commitment: true says."""

    permalink: str
    """The pick's stable public page, ``https://0xinsider.com/pick-of-the-day/picks/{pick_id}``."""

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


class PickOfTheDayLedgerUncommittedEntryDict(TypedDict):
    state: Literal["uncommitted"]
    pick_date: Date
    pick_rank: int
    pre_commitment: Literal[True]
    outcome: OutcomePickOfTheDayLedgerUncommittedEntryOrStr
    withdrawal_reason: NotRequired[WithdrawalReasonOrStr | None]
    matchup: NotRequired[str]
    category: NotRequired[str]
    resolved_at: RFC3339DateTime | None
    payload: PickOfTheDayUncommittedPayloadDict | None
    permalink: str
    pick_id: str
    publication_order: int
    is_free_selection: bool
    supersedes_pick_id: str | None
