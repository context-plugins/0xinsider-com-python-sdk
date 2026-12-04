from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market_holders_side_grades import MarketHoldersSideGrades, MarketHoldersSideGradesDict


class MarketHoldersTotals(SdkBaseModel):
    """Roster totals BEFORE any ``outcome`` or ``min_grade`` filter, so a page always knows the whole market it was cut
    from."""

    graded_count: int
    """Distinct graded wallets with net exposure; a two-sided wallet counts once."""

    yes_count: int
    no_count: int
    yes_shares: float
    no_shares: float
    yes_usd: float
    """Polymarket currentValue summed over the graded wallets netting YES."""

    no_usd: float
    """Polymarket currentValue summed over the graded wallets netting NO."""

    yes_grades: MarketHoldersSideGrades
    no_grades: MarketHoldersSideGrades


class MarketHoldersTotalsDict(TypedDict):
    graded_count: int
    yes_count: int
    no_count: int
    yes_shares: float
    no_shares: float
    yes_usd: float
    no_usd: float
    yes_grades: MarketHoldersSideGradesDict
    no_grades: MarketHoldersSideGradesDict
