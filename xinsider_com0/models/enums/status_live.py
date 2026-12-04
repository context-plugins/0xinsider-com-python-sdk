from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusLive(str, Enum):
    LIVE = "live"
    INSUFFICIENT = "insufficient"
    STALE = "stale"
    UNKNOWN = "unknown"
    DEGRADED = "degraded"

    __str__ = str.__str__


StatusLiveOrStr: TypeAlias = Annotated[StatusLive | str, open_enum_validator(StatusLive)]
