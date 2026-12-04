from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdmittedBy(str, Enum):
    """Which evaluation place in its sport the row took this refresh. most_held: a wider_holder place for up to 8
    markets per sport kicking off within 24 hours, most graded holders first, kept until kickoff while the holder page
    still shows a card or could not be read; also every in_play row, whose places go most graded holders first.
    soonest_kickoff: a wider_holder place among the sport's 8 soonest kickoffs, which is not kept. emerging_pile rows
    carry their source wider_holder row's value. Filter on most_held to keep the most-held selection. most_held_48h:
    every row of an admission=most_held_48h response, which is that opt-in selection (up to 8 markets per sport within
    48 hours, most graded holders first, recomputed every refresh), including a market a default place also evaluates;
    it never appears on a default response."""

    MOST_HELD = "most_held"
    SOONEST_KICKOFF = "soonest_kickoff"
    MOST_HELD_48H = "most_held_48h"

    __str__ = str.__str__


AdmittedByOrStr: TypeAlias = Annotated[AdmittedBy | str, open_enum_validator(AdmittedBy)]
