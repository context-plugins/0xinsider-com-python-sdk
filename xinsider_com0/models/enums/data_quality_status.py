from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataQualityStatus(str, Enum):
    """The trader body's whole-response data-quality status. Only fresh can satisfy max_age_s."""

    FRESH = "fresh"
    PARTIAL = "partial"
    UNKNOWN = "unknown"
    UNTRACKED = "untracked"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


DataQualityStatusOrStr: TypeAlias = Annotated[DataQualityStatus | str, open_enum_validator(DataQualityStatus)]
