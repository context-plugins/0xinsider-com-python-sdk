from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import Date, RFC3339DateTime, SdkBaseModel
from .enums.commitment_version import CommitmentVersionOrInt


class PickOfTheDayLedgerSealedEntry(SdkBaseModel):
    """An unresolved published pick. Carries only date, rank, hash, algorithm, seal instant and permalink. Kickoff and
    game identity are withheld; seal time remains public commitment provenance."""

    state: Literal["sealed"] = "sealed"
    pick_date: Date
    """ET product day the pick belongs to (YYYY-MM-DD)."""

    pick_rank: int
    """Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling."""

    commitment_hash: str
    """sha256(canonical_json(payload) || nonce), lowercase hex, no 0x prefix. Publishable the moment the pick releases:
    without the nonce it is not invertible."""

    commitment_algo: Literal["sha256(canonical_json(payload)||nonce)"] = "sha256(canonical_json(payload)||nonce)"
    """The construction the hash was taken with, stated in the response so a verifier never has to guess the
    serialization."""

    sealed_at: RFC3339DateTime
    """When the hash was frozen. Always strictly before kickoff: a pick that reaches kickoff unsealed stays unsealed
    forever, because a seal written after the game started would be a backdated proof."""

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


class PickOfTheDayLedgerSealedEntryDict(TypedDict):
    state: Literal["sealed"]
    pick_date: Date
    pick_rank: int
    commitment_hash: str
    commitment_algo: Literal["sha256(canonical_json(payload)||nonce)"]
    sealed_at: RFC3339DateTime
    permalink: str
    pick_id: str
    publication_order: int
    is_free_selection: bool
    supersedes_pick_id: str | None
    commitment_version: CommitmentVersionOrInt
