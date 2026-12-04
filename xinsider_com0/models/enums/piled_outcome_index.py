from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PiledOutcomeIndex(int, Enum):
    """Provider binary-column selector: 0 selects outcome_yes/token_id_yes; 1 selects outcome_no/token_id_no. It does
    not identify home/away or a participant. Use piled_side together with title/event context for display."""

    VALUE_0 = 0
    VALUE_1 = 1

    __str__ = str.__str__


PiledOutcomeIndexOrInt: TypeAlias = Annotated[PiledOutcomeIndex | int, open_enum_validator(PiledOutcomeIndex)]
