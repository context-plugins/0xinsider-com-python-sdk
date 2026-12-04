from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LargeTradesInsertedData(SdkBaseModel):
    """``large_trades_inserted`` data (Pro and Max): new large trades were ingested. It carries a count and no trade;
    subscribe to ``large_trade_inserted_v2`` for the trade itself. The deprecated spelling ``whale_trades_inserted``
    delivers the same object until its sunset on 2027-02-01 (#29352)."""

    count: int
    """Large trades the producing batch admitted."""


class LargeTradesInsertedDataDict(TypedDict):
    count: int
