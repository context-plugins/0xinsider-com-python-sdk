from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSports(str, Enum):
    FRESH = "fresh"
    STALE = "stale"
    NOT_LIVE = "not_live"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


StatusSportsOrStr: TypeAlias = Annotated[StatusSports | str, open_enum_validator(StatusSports)]
