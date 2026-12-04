from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RankingSourceEdgeHunterBoard(str, Enum):
    """live uses the current graded holder pile; db_only is a weaker stored-data fallback."""

    LIVE = "live"
    DB_ONLY = "db_only"

    __str__ = str.__str__


RankingSourceEdgeHunterBoardOrStr: TypeAlias = Annotated[
    RankingSourceEdgeHunterBoard | str, open_enum_validator(RankingSourceEdgeHunterBoard)
]
