from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market_smart_money_flow_market import MarketSmartMoneyFlowMarket, MarketSmartMoneyFlowMarketDict
from .sharp_money_smart_money_flow_market import SharpMoneySmartMoneyFlowMarket, SharpMoneySmartMoneyFlowMarketDict
from .smart_money_smart_money_flow_market import SmartMoneySmartMoneyFlowMarket, SmartMoneySmartMoneyFlowMarketDict


class SmartMoneyFlowMarket(SdkBaseModel):
    market: MarketSmartMoneyFlowMarket
    sharp_money: SharpMoneySmartMoneyFlowMarket
    """Sharp-money flow aggregate for the market (canonical; smart_money is a deprecated byte-identical alias)."""

    smart_money: SmartMoneySmartMoneyFlowMarket
    """Deprecated alias of sharp_money; byte-identical. Sunset 2027-02-01 (#29352): removed from V1 on that date; read
    sharp_money."""

    timeframe: str


class SmartMoneyFlowMarketDict(TypedDict):
    market: MarketSmartMoneyFlowMarketDict
    sharp_money: SharpMoneySmartMoneyFlowMarketDict
    smart_money: SmartMoneySmartMoneyFlowMarketDict
    timeframe: str
