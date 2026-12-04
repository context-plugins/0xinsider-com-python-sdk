from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Track(str, Enum):
    """The scoring track that raised the flag."""

    WHALE = "whale"
    FRESH_CONVICTION = "fresh_conviction"
    SLICED_POSITION = "sliced_position"

    __str__ = str.__str__


TrackOrStr: TypeAlias = Annotated[Track | str, open_enum_validator(Track)]
