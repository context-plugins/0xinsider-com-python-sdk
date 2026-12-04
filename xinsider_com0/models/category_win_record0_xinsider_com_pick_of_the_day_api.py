from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CategoryWinRecord0XinsiderComPickOfTheDayApi(SdkBaseModel):
    """The two counts ``category_win_rate`` is the ratio of, read from the same row: ``wins / decided`` equals the rate.
    Counts every resolved Polymarket market the wallet traded in the pick's canonical category (or in its game or
    league, when ``category_win_rate_game`` is present), at any position size; the counts are rebuilt daily. Present
    only with ``category_win_rate_status`` = ``measured``; absent otherwise and on payloads predating the field."""

    wins: int
    """Resolved markets in the category that this wallet closed with a profit."""

    decided: int
    """Resolved markets in the category that this wallet closed with a profit or a loss. A market resolved at zero
    realized P&L is in neither count."""


class CategoryWinRecord0XinsiderComPickOfTheDayApiDict(TypedDict):
    wins: int
    decided: int
