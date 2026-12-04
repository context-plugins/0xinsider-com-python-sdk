from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnrichmentStatus(str, Enum):
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


EnrichmentStatusOrStr: TypeAlias = Annotated[EnrichmentStatus | str, open_enum_validator(EnrichmentStatus)]
