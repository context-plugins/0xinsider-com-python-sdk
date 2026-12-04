from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..pick_of_the_day_ledger_opened_entry import PickOfTheDayLedgerOpenedEntry, PickOfTheDayLedgerOpenedEntryDict
from ..pick_of_the_day_ledger_sealed_entry import PickOfTheDayLedgerSealedEntry, PickOfTheDayLedgerSealedEntryDict
from ..pick_of_the_day_ledger_uncommitted_entry import (
    PickOfTheDayLedgerUncommittedEntry,
    PickOfTheDayLedgerUncommittedEntryDict,
)

PickOfTheDayLedgerEntry: TypeAlias = Annotated[
    (
        Annotated[PickOfTheDayLedgerSealedEntry, Tag("sealed")]
        | Annotated[PickOfTheDayLedgerOpenedEntry, Tag("opened")]
        | Annotated[PickOfTheDayLedgerUncommittedEntry, Tag("uncommitted")]
        | Unknown
    ),
    WireDiscriminator("state"),
]
"""One ledger entry. Read ``state`` to know which shape you have; the three are disjoint."""

PickOfTheDayLedgerEntryDict: TypeAlias = (
    PickOfTheDayLedgerSealedEntryDict | PickOfTheDayLedgerOpenedEntryDict | PickOfTheDayLedgerUncommittedEntryDict
)
