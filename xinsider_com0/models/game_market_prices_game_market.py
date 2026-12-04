from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.observation_source import ObservationSourceOrStr
from .unions.game_market_provider_prices import GameMarketProviderPrices, GameMarketProviderPricesDict


class GameMarketPricesGameMarket(SdkBaseModel):
    """Default provider moneyline state. Omitted when this market has no classified moneyline projection; incomplete and
    invalid projections remain explicit."""

    provider: GameMarketProviderPrices
    observed_at: RFC3339DateTime | None
    """Board cache vintage for Gamma or the older CLOB leg clock. Null when no reliable clock is available; never a
    Gamma-authored timestamp."""

    observation_source: ObservationSourceOrStr
    """The clock used for observed_at. board_snapshot is this service’s cache observation, not a provider source
    timestamp."""


class GameMarketPricesGameMarketDict(TypedDict):
    provider: GameMarketProviderPricesDict
    observed_at: RFC3339DateTime | None
    observation_source: ObservationSourceOrStr
