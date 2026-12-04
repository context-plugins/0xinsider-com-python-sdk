from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DirectionalSourceEdgeHunterBoard(str, Enum):
    """degraded means directional enrichment was unavailable."""

    LIVE = "live"
    DEGRADED = "degraded"

    __str__ = str.__str__


DirectionalSourceEdgeHunterBoardOrStr: TypeAlias = Annotated[
    DirectionalSourceEdgeHunterBoard | str, open_enum_validator(DirectionalSourceEdgeHunterBoard)
]
