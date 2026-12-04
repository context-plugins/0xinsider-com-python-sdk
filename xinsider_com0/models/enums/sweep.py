from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sweep(str, Enum):
    """win when every decided pick on the day won, loss when every one lost, over at least three decided (win or loss)
    picks with nothing pending. Omitted for every other day. A void is not a result: it neither lifts a day over the
    floor nor spoils a sweep."""

    WIN = "win"
    LOSS = "loss"

    __str__ = str.__str__


SweepOrStr: TypeAlias = Annotated[Sweep | str, open_enum_validator(Sweep)]
