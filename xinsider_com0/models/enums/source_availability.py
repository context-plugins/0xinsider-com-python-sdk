from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceAvailability(str, Enum):
    """Whether that half had a source body at all. not_applicable means the sport has no configured source for that
    half."""

    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"
    NOT_APPLICABLE = "not_applicable"

    __str__ = str.__str__


SourceAvailabilityOrStr: TypeAlias = Annotated[SourceAvailability | str, open_enum_validator(SourceAvailability)]
