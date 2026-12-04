from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ComboLifecycleStats(SdkBaseModel):
    splits: int
    merges: int
    redeems: int
    compresses: int
    split_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    merge_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    redeemed_shares: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    redeemed_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    compressed_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    last_event_at: RFC3339DateTime


class ComboLifecycleStatsDict(TypedDict):
    splits: int
    merges: int
    redeems: int
    compresses: int
    split_usdc: str
    merge_usdc: str
    redeemed_shares: str
    redeemed_usdc: str
    compressed_usdc: str
    last_event_at: RFC3339DateTime
