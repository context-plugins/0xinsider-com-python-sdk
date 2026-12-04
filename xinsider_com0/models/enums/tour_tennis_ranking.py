from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TourTennisRanking(str, Enum):
    """The player ranking tour."""

    ATP = "atp"
    WTA = "wta"

    __str__ = str.__str__


TourTennisRankingOrStr: TypeAlias = Annotated[TourTennisRanking | str, open_enum_validator(TourTennisRanking)]
