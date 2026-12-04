from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Changed(str, Enum):
    SCORES = "scores"
    STATUS = "status"
    PERIOD = "period"
    LIVE = "live"
    ENDED = "ended"

    __str__ = str.__str__


ChangedOrStr: TypeAlias = Annotated[Changed | str, open_enum_validator(Changed)]
