from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Monthly(SdkBaseModel):
    year: int
    month: int
    pnl: float
    markets_traded: int | None
    """The month's entries[].markets_traded summed: a market traded on several days counts once a day. null when a day
    of the month has total_volume and no markets_traded, a day whose stored fills include a market outside sports and
    esports, where a sum would undercount. A day with no stored fill, or above 20 times the wallet's median day, adds
    0."""


class MonthlyDict(TypedDict):
    year: int
    month: int
    pnl: float
    markets_traded: int | None
