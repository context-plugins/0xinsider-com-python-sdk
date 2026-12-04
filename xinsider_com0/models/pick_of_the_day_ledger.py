from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .unions.pick_of_the_day_ledger_entry import PickOfTheDayLedgerEntry, PickOfTheDayLedgerEntryDict


class PickOfTheDayLedger(SdkBaseModel):
    """The commitment ledger: every published pick, ascending, in the state its commitment is actually in. The counts
    are derived from entries in the same pass that builds it."""

    entries: list[PickOfTheDayLedgerEntry]
    """One entry per published (pick_date, pick_rank), ascending by pick_date then pick_rank."""

    entry_count: int
    """Number of entries, all states included."""

    sealed_count: int
    """Entries committed to and not yet settled."""

    opened_count: int
    """Entries committed to and verifiable now."""

    uncommitted_count: int
    """Entries carrying no commitment, so provable by nothing: the honest size of the unprovable part of the record. It
    only stops growing; no pick is ever retro-sealed."""


class PickOfTheDayLedgerDict(TypedDict):
    entries: list[PickOfTheDayLedgerEntryDict]
    entry_count: int
    sealed_count: int
    opened_count: int
    uncommitted_count: int
