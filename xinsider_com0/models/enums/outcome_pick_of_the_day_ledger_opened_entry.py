from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutcomePickOfTheDayLedgerOpenedEntry(str, Enum):
    """How the pick settled. Never pending: a pending pick is a sealed entry."""

    WIN = "win"
    LOSS = "loss"
    VOID = "void"

    __str__ = str.__str__


OutcomePickOfTheDayLedgerOpenedEntryOrStr: TypeAlias = Annotated[
    OutcomePickOfTheDayLedgerOpenedEntry | str, open_enum_validator(OutcomePickOfTheDayLedgerOpenedEntry)
]
