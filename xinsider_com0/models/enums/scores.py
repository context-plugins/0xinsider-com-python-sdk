from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scores(str, Enum):
    """available when a live-score frame supplied this game's scores."""

    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


ScoresOrStr: TypeAlias = Annotated[Scores | str, open_enum_validator(Scores)]
