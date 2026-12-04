from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side0XinsiderComGamesApi(str, Enum):
    """Which side of the game this market's YES leg pays. Soccer 1X2 legs are explicitly classified as home, draw or
    away by the provider projection. draw is a real value, not a competitor. Omitted when the provider projection cannot
    classify the leg, which is not the same as other."""

    HOME = "home"
    AWAY = "away"
    DRAW = "draw"
    OTHER = "other"

    __str__ = str.__str__


Side0XinsiderComGamesApiOrStr: TypeAlias = Annotated[
    Side0XinsiderComGamesApi | str, open_enum_validator(Side0XinsiderComGamesApi)
]
