from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceFreshness(str, Enum):
    """Freshness of the cached source body, never inferred from the response clock or the row count."""

    FRESH = "fresh"
    STALE = "stale"
    UNKNOWN = "unknown"
    NOT_APPLICABLE = "not_applicable"

    __str__ = str.__str__


SourceFreshnessOrStr: TypeAlias = Annotated[SourceFreshness | str, open_enum_validator(SourceFreshness)]
