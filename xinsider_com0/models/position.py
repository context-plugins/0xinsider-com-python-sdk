from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.freshness0_xinsider_com_positions_api import Freshness0XinsiderComPositionsApiOrStr
from .enums.side0_xinsider_com_positions_api import Side0XinsiderComPositionsApiOrStr
from .market0_xinsider_com_positions_api import Market0XinsiderComPositionsApi, Market0XinsiderComPositionsApiDict
from .position_exact_position import PositionExactPosition, PositionExactPositionDict
from .trader0_xinsider_com_positions_api import Trader0XinsiderComPositionsApi, Trader0XinsiderComPositionsApiDict


class Position(SdkBaseModel):
    id: str
    """Composite prefixed ID ``pos_<wallet>:<condition_id>:<outcome_index>``."""

    platform: Literal["polymarket"] = "polymarket"
    """Provider discriminator. Polymarket only."""

    wallet: str
    """Lowercased proxy wallet address."""

    side: Side0XinsiderComPositionsApiOrStr
    """Binary outcome side. Non-binary positions are not surfaced on V1."""

    token_id: str | None
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for this outcome; null when unavailable (e.g.
    unsynced markets)."""

    shares: float
    """Live share count from the wallet_positions mirror."""

    avg_price: Optional[float] = UNSET
    """Volume-weighted entry price for this leg."""

    current_value_usd: float
    """Current mark-to-market value in USD (always non-null on V1 — pre-reconcile rows are excluded)."""

    initial_value_usd: Optional[float] = UNSET
    cash_pnl: Optional[float] = UNSET
    """Unrealized P&L for the open position (Polymarket ``cashPnl``)."""

    realized_pnl: Optional[float] = UNSET
    """Closed-leg P&L rolled up (Polymarket ``realizedPnl``)."""

    exact: Optional[PositionExactPosition] = UNSET
    """Additive lossless source atoms for the display-safe position fields. Parse every ``value`` with decimal-safe
    arithmetic; never recover exact values from the numeric twins."""

    last_reconciled_at: Optional[RFC3339DateTime] = UNSET
    """Max updated_at across mirror legs for this pair."""

    freshness: Freshness0XinsiderComPositionsApiOrStr
    """Backend-computed staleness bucket derived from last_reconciled_at."""

    trader: Trader0XinsiderComPositionsApi
    market: Market0XinsiderComPositionsApi


class PositionDict(TypedDict):
    id: str
    platform: Literal["polymarket"]
    wallet: str
    side: Side0XinsiderComPositionsApiOrStr
    token_id: str | None
    shares: float
    avg_price: NotRequired[float]
    current_value_usd: float
    initial_value_usd: NotRequired[float]
    cash_pnl: NotRequired[float]
    realized_pnl: NotRequired[float]
    exact: NotRequired[PositionExactPositionDict]
    last_reconciled_at: NotRequired[RFC3339DateTime]
    freshness: Freshness0XinsiderComPositionsApiOrStr
    trader: Trader0XinsiderComPositionsApiDict
    market: Market0XinsiderComPositionsApiDict
