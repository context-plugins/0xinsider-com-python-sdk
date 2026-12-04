from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WithdrawalReasonPickOfTheDayLedgerOpenedEntry(str, Enum):
    """Why the site withdrew this pick from its track record, or null when the pick counts. provider_game_cancelled:
    Polymarket marked the game Cancelled while the pick was pending. published_after_kickoff: the pick was published at
    or after its game started, including a suspended match that resumed later, so it was never a pre-game pick; this can
    be set after the pick settled. A withdrawn pick keeps its commitment and its real outcome here, but the site's
    record leaves it out of every count and money figure. Not part of the hashed payload, so it never moves
    commitment_hash."""

    PROVIDER_GAME_CANCELLED = "provider_game_cancelled"
    PUBLISHED_AFTER_KICKOFF = "published_after_kickoff"

    __str__ = str.__str__


WithdrawalReasonPickOfTheDayLedgerOpenedEntryOrStr: TypeAlias = Annotated[
    WithdrawalReasonPickOfTheDayLedgerOpenedEntry | str,
    open_enum_validator(WithdrawalReasonPickOfTheDayLedgerOpenedEntry),
]
