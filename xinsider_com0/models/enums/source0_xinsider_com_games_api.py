from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source0XinsiderComGamesApi(str, Enum):
    """Which board half produced this game."""

    LIVE = "live"
    UPCOMING = "upcoming"

    __str__ = str.__str__


Source0XinsiderComGamesApiOrStr: TypeAlias = Annotated[
    Source0XinsiderComGamesApi | str, open_enum_validator(Source0XinsiderComGamesApi)
]
