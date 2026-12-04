from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.action0_xinsider_com_traders_api import Action0XinsiderComTradersApiOrStr
from .enums.outcome_side import OutcomeSideOrStr


class PositionTimelineEvent(SdkBaseModel):
    id: str
    """Prefixed ID (pe_...)."""

    event_timestamp: RFC3339DateTime
    """ISO 8601 timestamp of the on-chain fill."""

    action: Action0XinsiderComTradersApiOrStr
    """The wallet's own side of this fill: buy or sell."""

    outcome_side: OutcomeSideOrStr
    token_id: str | None
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for this outcome; null when unavailable (e.g.
    unsynced markets)."""

    amount_delta: float
    """Signed share delta (+ on buy, − on sell)."""

    price: float
    """Fill price in USDC per share, in [0,1]."""

    usdc_notional: float
    """Positive USDC notional of the fill."""

    tx_hash: str
    """Polygon transaction hash of the fill."""

    running_amount: float
    """Cumulative signed stored-fill amount for this outcome after this fill, including older pages. Stable across
    limits/cursors for unchanged source history. Excludes split, merge, redemption and neg-risk activity; not complete
    holdings. Incomplete fill history can also leave a negative amount."""

    running_avg_price: float
    """Cumulative buy-weighted average of stored fills for this outcome, including older pages; not provider
    current-position avgPrice. Sells do not change this value. 0 when no stored buys have occurred yet."""


class PositionTimelineEventDict(TypedDict):
    id: str
    event_timestamp: RFC3339DateTime
    action: Action0XinsiderComTradersApiOrStr
    outcome_side: OutcomeSideOrStr
    token_id: str | None
    amount_delta: float
    price: float
    usdc_notional: float
    tx_hash: str
    running_amount: float
    running_avg_price: float
