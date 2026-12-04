from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel


class Drawdown(SdkBaseModel):
    date: Date
    cumulative_profit: float
    drawdown: float


class DrawdownDict(TypedDict):
    date: Date
    cumulative_profit: float
    drawdown: float
