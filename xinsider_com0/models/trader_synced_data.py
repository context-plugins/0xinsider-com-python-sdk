from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TraderSyncedData(SdkBaseModel):
    """``trader_synced`` data: a tracked wallet finished a sync pass and has a fresh grade. The deprecated spelling
    ``whale_trader_synced`` delivers the same object until its sunset on 2027-02-01 (#29352)."""

    trader_id: int
    """0xinsider's numeric id for the wallet."""

    wallet: str
    """Proxy wallet address."""


class TraderSyncedDataDict(TypedDict):
    trader_id: int
    wallet: str
