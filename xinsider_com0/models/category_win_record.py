from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CategoryWinRecord(SdkBaseModel):
    """The two counts ``category_win_rate`` is the ratio of, from the same row: ``wins / decided`` equals the rate.
    Every resolved Polymarket market the wallet traded in the market's canonical category, at any position size, rebuilt
    daily. Present only with ``category_win_rate_status`` = ``measured``."""

    wins: int
    """Resolved markets in the category that this wallet closed with a profit."""

    decided: int
    """Resolved markets in the category that this wallet closed with a profit or a loss. A market resolved at zero
    realized P&L is in neither count."""


class CategoryWinRecordDict(TypedDict):
    wins: int
    decided: int
