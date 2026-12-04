from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutcomePickOfTheDayLedgerUncommittedEntry(str, Enum):
    """How the pick settled, or pending."""

    PENDING = "pending"
    WIN = "win"
    LOSS = "loss"
    VOID = "void"

    __str__ = str.__str__


OutcomePickOfTheDayLedgerUncommittedEntryOrStr: TypeAlias = Annotated[
    OutcomePickOfTheDayLedgerUncommittedEntry | str, open_enum_validator(OutcomePickOfTheDayLedgerUncommittedEntry)
]
