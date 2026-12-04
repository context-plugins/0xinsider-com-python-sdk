from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XinsiderComGamesApi(str, Enum):
    SCHEDULED = "scheduled"
    LIVE = "live"
    PAUSED = "paused"
    ENDED = "ended"
    POSTPONED = "postponed"
    CANCELLED = "cancelled"
    SUSPENDED = "suspended"
    DELAYED = "delayed"
    UNKNOWN = "unknown"

    __str__ = str.__str__


Status0XinsiderComGamesApiOrStr: TypeAlias = Annotated[
    Status0XinsiderComGamesApi | str, open_enum_validator(Status0XinsiderComGamesApi)
]
