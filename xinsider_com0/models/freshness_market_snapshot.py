from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market_snapshot_freshness import MarketSnapshotFreshness, MarketSnapshotFreshnessDict
from .market_snapshot_freshness_freshness import MarketSnapshotFreshnessFreshness, MarketSnapshotFreshnessFreshnessDict


class FreshnessMarketSnapshot(SdkBaseModel):
    market_data: MarketSnapshotFreshness
    top_of_book: MarketSnapshotFreshness
    live_sports: MarketSnapshotFreshnessFreshness
    """Freshness requires the dedicated two-second post-publication marker to match the retained vintage and
    non-invalidated data timestamp; timestamp presence alone is insufficient. as_of records compute start, so
    stale_after_s is omitted rather than implying as_of plus two seconds. Missing membership is not_live only in a fresh
    source; stale membership remains stale and unreadable source data is unavailable. Repeated lookups reuse the shared
    payload and typed index for an unchanged generation."""


class FreshnessMarketSnapshotDict(TypedDict):
    market_data: MarketSnapshotFreshnessDict
    top_of_book: MarketSnapshotFreshnessDict
    live_sports: MarketSnapshotFreshnessFreshnessDict
