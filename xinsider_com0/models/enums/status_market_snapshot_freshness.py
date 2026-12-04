from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMarketSnapshotFreshness(str, Enum):
    FRESH = "fresh"
    STALE = "stale"
    AVAILABLE = "available"
    NOT_LIVE = "not_live"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


StatusMarketSnapshotFreshnessOrStr: TypeAlias = Annotated[
    StatusMarketSnapshotFreshness | str, open_enum_validator(StatusMarketSnapshotFreshness)
]
