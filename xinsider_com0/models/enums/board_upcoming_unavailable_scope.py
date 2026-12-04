from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BoardUpcomingUnavailableScope(str, Enum):
    CATEGORY = "category"
    NFL = "nfl"
    CFB = "cfb"
    NBA = "nba"
    WNBA = "wnba"
    EUROLEAGUE_BASKETBALL = "euroleague-basketball"
    NHL = "nhl"
    MLS = "mls"
    VALORANT = "valorant"
    LEAGUE_OF_LEGENDS = "league-of-legends"
    COUNTER_STRIKE_2 = "counter-strike-2"
    DOTA_2 = "dota-2"
    REGISTRY = "registry"
    UNION = "union"
    WAVE = "wave"

    __str__ = str.__str__


BoardUpcomingUnavailableScopeOrStr: TypeAlias = Annotated[
    BoardUpcomingUnavailableScope | str, open_enum_validator(BoardUpcomingUnavailableScope)
]
