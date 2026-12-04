from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SuspicionTrack(str, Enum):
    """Persisted scorer track. Null when a legacy row has no stored track label."""

    WHALE = "whale"
    FRESH_CONVICTION = "fresh_conviction"
    SLICED_POSITION = "sliced_position"

    __str__ = str.__str__


SuspicionTrackOrStr: TypeAlias = Annotated[SuspicionTrack | str, open_enum_validator(SuspicionTrack)]
