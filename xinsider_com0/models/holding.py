from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Holding(SdkBaseModel):
    outcome_index: int
    """0 = Yes, 1 = No."""

    outcome_label: Optional[str] = UNSET
    """The market's label for this outcome."""

    token_id: str | None
    """Polymarket CLOB token id for this outcome; null for an unsynced market."""

    share_count: float
    """Shares held on this outcome."""

    avg_entry_price: Optional[float] = UNSET
    """Provider average entry price for this outcome."""

    current_price: Optional[float] = UNSET
    """Provider mark price for this outcome."""

    value_usd: Optional[float] = UNSET
    """Provider currentValue for this outcome. An absent key means unavailable, not zero."""

    unrealized_pnl: Optional[float] = UNSET
    """Provider unrealized P&L for this outcome. An absent key means unavailable, not break-even."""


class HoldingDict(TypedDict):
    outcome_index: int
    outcome_label: NotRequired[str]
    token_id: str | None
    share_count: float
    avg_entry_price: NotRequired[float]
    current_price: NotRequired[float]
    value_usd: NotRequired[float]
    unrealized_pnl: NotRequired[float]
