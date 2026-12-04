from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WithdrawalReason(str, Enum):
    """Omitted while the pick is pending; once it settles, why the site withdrew it from its track record, or null when
    the pick counts. provider_game_cancelled: Polymarket marked the game Cancelled while the pick was pending.
    published_after_kickoff: the pick was published at or after its game started, including a suspended match that
    resumed later, so it was never a pre-game pick; this can be set after the pick settled. A withdrawn pick stays here
    with its real outcome, but the site's record leaves it out of every count and money figure."""

    PROVIDER_GAME_CANCELLED = "provider_game_cancelled"
    PUBLISHED_AFTER_KICKOFF = "published_after_kickoff"

    __str__ = str.__str__


WithdrawalReasonOrStr: TypeAlias = Annotated[WithdrawalReason | str, open_enum_validator(WithdrawalReason)]
