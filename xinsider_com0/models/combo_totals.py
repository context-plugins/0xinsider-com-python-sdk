from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.last_fill_action import LastFillActionOrStr


class ComboTotals(SdkBaseModel):
    fills: int
    volume_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    largest_fill_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    first_fill_at: RFC3339DateTime
    last_fill_at: RFC3339DateTime
    last_fill_price_yes: str | None
    """Last taker execution normalized to YES; not a current quote."""

    last_fill_outcome_index: int
    last_fill_action: LastFillActionOrStr


class ComboTotalsDict(TypedDict):
    fills: int
    volume_usdc: str
    largest_fill_usdc: str
    first_fill_at: RFC3339DateTime
    last_fill_at: RFC3339DateTime
    last_fill_price_yes: str | None
    last_fill_outcome_index: int
    last_fill_action: LastFillActionOrStr
