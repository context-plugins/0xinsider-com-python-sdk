from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_active import StatusActiveOrStr


class MarketMarketSnapshot(SdkBaseModel):
    id: str
    condition_id: str
    provider: str
    title: str | None
    slug: str | None
    page_slug: str | None
    event_slug: str | None
    category: str | None
    status: StatusActiveOrStr
    """closed once Polymarket has closed trading or the market has resolved; active otherwise. The same rule labels a
    market on markets/search, markets/explore and market/{condition_id}/snapshot."""

    description: str | None
    image: str | None
    series_slug: str | None
    """Polymarket series slug from the canonical identity row, null when unavailable. A sports series identifies a
    league and must not be used as a per-matchup grouping key."""

    market_type: str | None
    """Always null. Deprecated (#24169): 0xinsider has never stored a value for this field. The key stays on the wire
    until its sunset on 2027-02-01 (#29352), when it is removed; do not read it."""

    market_result: str | None
    """Always null. Deprecated (#24169): 0xinsider stores no value for this field on a Polymarket market. The key stays
    on the wire until its sunset on 2027-02-01 (#29352), when it is removed; do not read it. market.status and
    market.resolved_at say whether the market has closed or resolved."""

    created_at: RFC3339DateTime | None
    end_date: RFC3339DateTime | None
    resolved_at: RFC3339DateTime | None


class MarketMarketSnapshotDict(TypedDict):
    id: str
    condition_id: str
    provider: str
    title: str | None
    slug: str | None
    page_slug: str | None
    event_slug: str | None
    category: str | None
    status: StatusActiveOrStr
    description: str | None
    image: str | None
    series_slug: str | None
    market_type: str | None
    market_result: str | None
    created_at: RFC3339DateTime | None
    end_date: RFC3339DateTime | None
    resolved_at: RFC3339DateTime | None
