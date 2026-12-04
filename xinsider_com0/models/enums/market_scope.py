from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketScope(str, Enum):
    """Which markets the report counts. sports_and_esports for a period that ends on or after 2026-10-21: totals,
    categories, top trades and the grade cohort cover sports and esports markets only. all_markets for an earlier
    period, whose stored report keeps every Polymarket market it published."""

    ALL_MARKETS = "all_markets"
    SPORTS_AND_ESPORTS = "sports_and_esports"

    __str__ = str.__str__


MarketScopeOrStr: TypeAlias = Annotated[MarketScope | str, open_enum_validator(MarketScope)]
