from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateComboCoverage(str, Enum):
    PAUSED = "paused"
    UNINITIALIZED = "uninitialized"
    STALE = "stale"
    BACKFILLING = "backfilling"
    LIVE = "live"

    __str__ = str.__str__


StateComboCoverageOrStr: TypeAlias = Annotated[StateComboCoverage | str, open_enum_validator(StateComboCoverage)]
