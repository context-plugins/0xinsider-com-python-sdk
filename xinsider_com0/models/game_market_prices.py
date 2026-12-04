from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.observation_source import ObservationSourceOrStr
from .unions.game_market_provider_prices import GameMarketProviderPrices, GameMarketProviderPricesDict


class GameMarketPrices(SdkBaseModel):
    """Provider-owned moneyline state with the observation clock that can be compared with game freshness."""

    provider: GameMarketProviderPrices
    observed_at: RFC3339DateTime | None
    """Board cache vintage for Gamma or the older CLOB leg clock. Null when no reliable clock is available; never a
    Gamma-authored timestamp."""

    observation_source: ObservationSourceOrStr
    """The clock used for observed_at. board_snapshot is this service’s cache observation, not a provider source
    timestamp."""


class GameMarketPricesDict(TypedDict):
    provider: GameMarketProviderPricesDict
    observed_at: RFC3339DateTime | None
    observation_source: ObservationSourceOrStr
