from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ComboWindowStats(SdkBaseModel):
    fills: int
    volume_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    distinct_traders: int
    largest_fill_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""


class ComboWindowStatsDict(TypedDict):
    fills: int
    volume_usdc: str
    distinct_traders: int
    largest_fill_usdc: str
