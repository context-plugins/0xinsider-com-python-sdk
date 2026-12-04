from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_active import StatusActiveOrStr
from .freshness import Freshness, FreshnessDict
from .score_components import ScoreComponents, ScoreComponentsDict


class ExploreMarket(SdkBaseModel):
    id: str
    condition_id: str
    title: str
    """Non-empty market title."""

    slug: str | None
    """Provider-native market slug."""

    url_slug: str | None
    """First-party market page slug used for internal links."""

    image: str | None
    icon: str | None
    category: str | None
    platform: Literal["polymarket"] = "polymarket"
    """Provider platform. Always polymarket, or null when the row carries no stored value."""

    status: StatusActiveOrStr
    """closed once Polymarket has closed trading or the market has resolved; active otherwise. The same rule labels a
    market on markets/search, markets/explore and market/{condition_id}/snapshot."""

    volume: float | None
    """Polymarket's traded-volume figure for the market, as last stored: cumulative taker volume in shares, each counted
    at its $1 settlement value, not the cash that changed hands (100 shares bought at $0.40 add 100, not 40). It can lag
    Polymarket's current figure. sort=volume orders by it. Null when unavailable."""

    liquidity: float | None
    large_trade_count: int | None
    """Canonical key since #16304 (Polymarket's noun is large trade); whale_trade_count is its deprecated spelling,
    emitted beside it with the same value until its sunset on 2027-02-01 (#29352)."""

    whale_trade_count: int | None
    """Deprecated spelling of large_trade_count, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    removed from V1 on that date; read large_trade_count."""

    large_trade_distinct_wallets: int | None
    """Canonical key since #16304; whale_distinct_wallets is its deprecated spelling, emitted beside it with the same
    value until its sunset on 2027-02-01 (#29352)."""

    whale_distinct_wallets: int | None
    """Deprecated spelling of large_trade_distinct_wallets, emitted beside it with the same value. Sunset 2027-02-01
    (#29352): removed from V1 on that date; read large_trade_distinct_wallets."""

    large_trade_total_usd: float | None
    """Canonical key since #16304; whale_total_usd is its deprecated spelling, emitted beside it with the same value
    until its sunset on 2027-02-01 (#29352)."""

    whale_total_usd: float | None
    """Deprecated spelling of large_trade_total_usd, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    removed from V1 on that date; read large_trade_total_usd."""

    large_trade_last_at: RFC3339DateTime | None
    """Canonical key since #16304; whale_last_trade_at is its deprecated spelling, emitted beside it with the same value
    until its sunset on 2027-02-01 (#29352)."""

    whale_last_trade_at: RFC3339DateTime | None
    """Deprecated spelling of large_trade_last_at, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    removed from V1 on that date; read large_trade_last_at."""

    end_date: RFC3339DateTime | None
    created_at: RFC3339DateTime | None
    outcome_yes: str | None
    token_id_yes: str | None
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the YES outcome; null when unavailable (e.g.
    unsynced markets)."""

    outcome_no: str | None
    token_id_no: str | None
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the NO outcome; null when unavailable (e.g.
    unsynced markets)."""

    event_slug: str | None
    smart_score: float | None
    smart_count: int | None
    smart_label: str | None
    """The outcome graded money leans toward RELATIVE TO THE PRICE: named only when the graded money's share of a side
    diverges from that side's price-implied share by at least 10 points, with at least $500 on the leaning side and
    outside the crowded-side guard. Null when the money sits with the price (no lean), when there is no graded money, or
    when the price is unavailable. The same rule as the market page."""

    sharp_money_as_of: RFC3339DateTime | None
    """When the oldest stored smart-money wallet behind this split (smart_score, smart_count and smart_label) last
    finished syncing. Graded wallets sync on different schedules, so this is often hours or days ago. Some holdings in
    the split can come from a Polymarket holder read cached for up to 3 minutes, which this time does not describe. Null
    when there is no split or a wallet's sync time is unknown."""

    outcome_yes_label: str | None
    """Display label for the YES/outcome_index=0 side, enriched from provider outcome metadata when available."""

    outcome_no_label: str | None
    """Display label for the NO/outcome_index=1 side, enriched from provider outcome metadata when available."""

    outcome_yes_provider_id: int | None
    """Provider-owned YES/outcome_index=0 identifier when available for trade-ticket wiring."""

    outcome_no_provider_id: int | None
    """Provider-owned NO/outcome_index=1 identifier when available for trade-ticket wiring."""

    open_interest: float | None
    oi_change_pct: float | None
    price_points: list[list[float]] | None
    no_price_points: list[list[float]] | None
    last_price: float | None
    no_last_price: float | None
    change_pct_24h: float | None
    no_change_pct_24h: float | None
    discover_score: float | None
    """Backend-owned deterministic market discovery score used by the hot sort."""

    score_components: ScoreComponents
    freshness: Freshness


class ExploreMarketDict(TypedDict):
    id: str
    condition_id: str
    title: str
    slug: str | None
    url_slug: str | None
    image: str | None
    icon: str | None
    category: str | None
    platform: Literal["polymarket"]
    status: StatusActiveOrStr
    volume: float | None
    liquidity: float | None
    large_trade_count: int | None
    whale_trade_count: int | None
    large_trade_distinct_wallets: int | None
    whale_distinct_wallets: int | None
    large_trade_total_usd: float | None
    whale_total_usd: float | None
    large_trade_last_at: RFC3339DateTime | None
    whale_last_trade_at: RFC3339DateTime | None
    end_date: RFC3339DateTime | None
    created_at: RFC3339DateTime | None
    outcome_yes: str | None
    token_id_yes: str | None
    outcome_no: str | None
    token_id_no: str | None
    event_slug: str | None
    smart_score: float | None
    smart_count: int | None
    smart_label: str | None
    sharp_money_as_of: RFC3339DateTime | None
    outcome_yes_label: str | None
    outcome_no_label: str | None
    outcome_yes_provider_id: int | None
    outcome_no_provider_id: int | None
    open_interest: float | None
    oi_change_pct: float | None
    price_points: list[list[float]] | None
    no_price_points: list[list[float]] | None
    last_price: float | None
    no_last_price: float | None
    change_pct_24h: float | None
    no_change_pct_24h: float | None
    discover_score: float | None
    score_components: ScoreComponentsDict
    freshness: FreshnessDict
