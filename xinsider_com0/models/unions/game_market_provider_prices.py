from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Tag

from ...core import Unknown, WireDiscriminator
from ..game_market_price_incomplete import GameMarketPriceIncomplete, GameMarketPriceIncompleteDict
from ..game_market_price_invalid import GameMarketPriceInvalid, GameMarketPriceInvalidDict
from ..game_market_price_paired import GameMarketPricePaired, GameMarketPricePairedDict

GameMarketProviderPrices: TypeAlias = Annotated[
    (
        Annotated[GameMarketPricePaired, Tag("paired")]
        | Annotated[GameMarketPriceIncomplete, Tag("incomplete")]
        | Annotated[GameMarketPriceInvalid, Tag("invalid")]
        | Unknown
    ),
    WireDiscriminator("state"),
]

GameMarketProviderPricesDict: TypeAlias = (
    GameMarketPricePairedDict | GameMarketPriceIncompleteDict | GameMarketPriceInvalidDict
)
