from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import Date, RFC3339DateTime, SdkBaseModel
from .enums.commitment_version import CommitmentVersionOrInt
from .enums.outcome_pick_of_the_day_ledger_opened_entry import OutcomePickOfTheDayLedgerOpenedEntryOrStr
from .enums.withdrawal_reason_pick_of_the_day_ledger_opened_entry import (
    WithdrawalReasonPickOfTheDayLedgerOpenedEntryOrStr,
)
from .unions.pick_of_the_day_commitment_payload import PickOfTheDayCommitmentPayload, PickOfTheDayCommitmentPayloadDict


class PickOfTheDayLedgerOpenedEntry(SdkBaseModel):
    """A settled pick whose commitment is open: the nonce plus the exact payload the hash was taken over. Concatenate
    the payload bytes as received with the decoded nonce and sha256 them to reproduce commitment_hash."""

    state: Literal["opened"] = "opened"
    pick_date: Date
    """ET product day the pick belongs to (YYYY-MM-DD)."""

    pick_rank: int
    """Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling."""

    commitment_hash: str
    """sha256(canonical_json(payload) || nonce), lowercase hex, no 0x prefix. Publishable the moment the pick releases:
    without the nonce it is not invertible."""

    commitment_nonce: str
    """The 32-byte nonce the hash was taken over, lowercase hex, no 0x prefix. Secret while the pick is live: a pick
    payload is low entropy, so a published nonce on a live pick would hand out the backed side."""

    commitment_algo: Literal["sha256(canonical_json(payload)||nonce)"] = "sha256(canonical_json(payload)||nonce)"
    """The construction the hash was taken with, stated in the response so a verifier never has to guess the
    serialization."""

    sealed_at: RFC3339DateTime
    """When the hash was frozen. Always strictly before kickoff: a pick that reaches kickoff unsealed stays unsealed
    forever, because a seal written after the game started would be a backdated proof."""

    resolved_at: RFC3339DateTime | None
    """When outcome was LAST written to a settled value, or null when that instant is unknown. It moves with a corrected
    market re-mapping an already-settled pick, while commitment_hash stays untouched -- which is how a mirror that keeps
    history sees a correction."""

    kickoff: RFC3339DateTime
    """The frozen provider kickoff in the canonical payload form: whole seconds, UTC, literal Z. This exact string
    reappears inside payload.kickoff when the pick opens."""

    payload: PickOfTheDayCommitmentPayload
    """Select using the entry commitment_version, never implicit payload shape. All historic v1 hashes remain
    unchanged."""

    outcome: OutcomePickOfTheDayLedgerOpenedEntryOrStr
    """How the pick settled. Never pending: a pending pick is a sealed entry."""

    withdrawal_reason: WithdrawalReasonPickOfTheDayLedgerOpenedEntryOrStr | None
    """Why the site withdrew this pick from its track record, or null when the pick counts. provider_game_cancelled:
    Polymarket marked the game Cancelled while the pick was pending. published_after_kickoff: the pick was published at
    or after its game started, including a suspended match that resumed later, so it was never a pre-game pick; this can
    be set after the pick settled. A withdrawn pick keeps its commitment and its real outcome here, but the site's
    record leaves it out of every count and money figure. Not part of the hashed payload, so it never moves
    commitment_hash."""

    matchup: str
    """Frozen matchup, for a reader."""

    category: str
    """Frozen canonical sport bucket (for example Basketball or MMA), not the exact public league identity; the archive
    owns that."""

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

    commitment_version: CommitmentVersionOrInt
    """Explicit proof provenance: 1 retains historic eight-field canonical JSON; 2 binds stable pick_id and version
    without pick_rank."""


class PickOfTheDayLedgerOpenedEntryDict(TypedDict):
    state: Literal["opened"]
    pick_date: Date
    pick_rank: int
    commitment_hash: str
    commitment_nonce: str
    commitment_algo: Literal["sha256(canonical_json(payload)||nonce)"]
    sealed_at: RFC3339DateTime
    resolved_at: RFC3339DateTime | None
    kickoff: RFC3339DateTime
    payload: PickOfTheDayCommitmentPayloadDict
    outcome: OutcomePickOfTheDayLedgerOpenedEntryOrStr
    withdrawal_reason: WithdrawalReasonPickOfTheDayLedgerOpenedEntryOrStr | None
    matchup: str
    category: str
    permalink: str
    pick_id: str
    publication_order: int
    is_free_selection: bool
    supersedes_pick_id: str | None
    commitment_version: CommitmentVersionOrInt
