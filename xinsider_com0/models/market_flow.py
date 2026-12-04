from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market0_xinsider_com_markets_api import Market0XinsiderComMarketsApi, Market0XinsiderComMarketsApiDict
from .sharp_money import SharpMoney, SharpMoneyDict
from .smart_money import SmartMoney, SmartMoneyDict


class MarketFlow(SdkBaseModel):
    market: Market0XinsiderComMarketsApi
    sharp_money: SharpMoney
    """Outcome-aware flow from all tracked whale trades in the window, without a grade filter. BUY YES and SELL NO add
    net exposure; BUY NO and SELL YES subtract it. Gross buy/sell volumes count both outcomes. Top positions are
    separately graded. Direction uses unrounded net: negative is NO, otherwise YES; the zero tie-break is not
    conviction. Canonical; smart_money is a deprecated byte-identical alias."""

    smart_money: SmartMoney
    """Deprecated alias of sharp_money; byte-identical. Sunset 2027-02-01 (#29352): removed from V1 on that date; read
    sharp_money."""

    timeframe: str


class MarketFlowDict(TypedDict):
    market: Market0XinsiderComMarketsApiDict
    sharp_money: SharpMoneyDict
    smart_money: SmartMoneyDict
    timeframe: str
