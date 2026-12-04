from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PiledOutcomeIndexEdgeHunterSignal(int, Enum):
    VALUE_0 = 0
    VALUE_1 = 1

    __str__ = str.__str__


PiledOutcomeIndexEdgeHunterSignalOrInt: TypeAlias = Annotated[
    PiledOutcomeIndexEdgeHunterSignal | int, open_enum_validator(PiledOutcomeIndexEdgeHunterSignal)
]
