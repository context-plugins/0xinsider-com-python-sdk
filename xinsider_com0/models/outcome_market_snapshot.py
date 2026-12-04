from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.side_outcome import SideOutcomeOrStr
from .market_snapshot_top_of_book import MarketSnapshotTopOfBook, MarketSnapshotTopOfBookDict


class OutcomeMarketSnapshot(SdkBaseModel):
    side: SideOutcomeOrStr
    label: str
    token_id: Optional[str] = UNSET
    current_price: Optional[float] = UNSET
    """The outcome's display price, the probability Polymarket shows for it: the midpoint of the cached top of book when
    the spread is at most 0.10, otherwise the token's last trade price. Omitted when neither is known, including a book
    wider than 0.10 with no last trade on record; top_of_book still carries that book's best_bid and best_ask.
    expand=trust explains a missing value in trust.current_price."""

    top_of_book: MarketSnapshotTopOfBook


class OutcomeMarketSnapshotDict(TypedDict):
    side: SideOutcomeOrStr
    label: str
    token_id: NotRequired[str]
    current_price: NotRequired[float]
    top_of_book: MarketSnapshotTopOfBookDict
