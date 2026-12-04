from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Freshness0XinsiderComPositionsApi(str, Enum):
    """Backend-computed staleness bucket derived from last_reconciled_at."""

    FRESH = "fresh"
    REFRESHING = "refreshing"
    STALE = "stale"
    UNKNOWN = "unknown"

    __str__ = str.__str__


Freshness0XinsiderComPositionsApiOrStr: TypeAlias = Annotated[
    Freshness0XinsiderComPositionsApi | str, open_enum_validator(Freshness0XinsiderComPositionsApi)
]
