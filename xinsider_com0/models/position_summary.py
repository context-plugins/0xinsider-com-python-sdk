from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class PositionSummary(SdkBaseModel):
    """Aggregate position and P&L coverage for the trader, over its synced markets. Since 2026-10-27 (#29366) a wallet
    that holds a sports or esports market has only sports and esports markets synced, so markets_synced,
    markets_resolved, markets_open, unrealized_mtm, cost_basis_locked and the resolved win figures cover those markets;
    before, they covered every Polymarket market. A wallet with no sports or esports market can still carry older
    markets of other categories until they are deleted. markets_total, total_realized_pnl and synced_realized_pnl still
    cover every Polymarket market of the wallet. Omitted entirely (key absent, never null) when the trader is not in the
    local database or native net economics is unavailable. Realized fields remain numbers when present, including a
    genuine zero."""

    markets_total: int | None
    """Polymarket's count of the markets the wallet traded, every category, when known; null when the provider total is
    unavailable."""

    markets_synced: int
    """Markets with locally synced position rows."""

    markets_pruned: int
    """Markets outside sports and esports that the wallet traded and whose synced rows 0xinsider deleted, counted when
    they were deleted (from 2026-10-27, #29366); 0 when none were. Not in markets_synced or any other count here;
    sync_coverage adds it to markets_synced so both sides of that ratio count every category."""

    markets_unstored: int
    """Markets outside sports and esports that the wallet first traded since 2026-10-26, which 0xinsider does not store,
    counted as the wallet syncs (#30165); 0 when none are. Not in markets_synced, markets_pruned or any other count
    here; sync_coverage adds it with markets_pruned to markets_synced."""

    markets_combo: int
    """Combo markets the wallet traded, as maker or taker, counted from the combo fills 0xinsider indexes from the chain
    (#30218); 0 when it traded none. Polymarket counts each combo as one market in markets_total, and no position read
    lists one, so a combo is in no other count here; sync_coverage adds it with markets_pruned and markets_unstored to
    markets_synced."""

    markets_resolved: int
    """Synced markets that have resolved."""

    markets_open: int
    """Synced markets still open with residual value (open positions with current value > 0)."""

    sync_coverage: float
    """markets_synced plus markets_pruned plus markets_unstored plus markets_combo, divided by markets_total when the
    provider total is known (capped at 1.0); 0.0-1.0. Both sides count every category: no Polymarket count of a wallet's
    sports and esports markets exists, so the ratio does not estimate one. When markets_total is unknown or not positive
    (null, 0, or negative), this is 1.0 if that sum is positive (else 0.0), so cross-check markets_total before treating
    1.0 as full coverage."""

    synced_realized_pnl: float
    """Native net realized P&L (USD) over every Polymarket market of the wallet, including credited rebates, minus the
    stored realized component of synced open positions with positive current value. Rebates are credited to the account,
    not to a position, so every credited rebate stays in this figure. NUMERIC arithmetic precedes conversion to a JSON
    number."""

    total_realized_pnl: float
    """Native net realized P&L (USD) over every Polymarket market of the wallet, including credited rebates, read
    directly from the accounting snapshot. For the sports and esports figure read trader.pnl.in_scope.realized_pnl.
    Position sync_coverage is separate from this accounting basis."""

    unrealized_mtm: float
    """Mark-to-market unrealized P&L (USD) on open positions in synced markets."""

    cost_basis_locked: float
    """Cost basis (USD) currently tied up in open positions in synced markets."""

    resolved_win_rate: float | None
    """Win rate as a percentage (0-100): resolved_wins over resolved_decided. A resolved market that settled at exactly
    zero realized P&L (a void, a refund, a fully hedged position) is neither a win nor a loss and is not in the
    denominator, the same rule the leaderboard applies; null when no resolved market was decided. It is the rule of
    trader.stats.win_rate, read from the synced rows at request time; stats.win_rate is the stored figure the profile
    shows, refreshed by each sync and a few minutes after a closed-history write. context.md prints one Market win rate,
    stats.win_rate."""

    resolved_wins: int | None
    """Resolved markets that settled at positive realized P&L: the win-rate numerator. Additive; null only on a summary
    cached before the field existed."""

    resolved_decided: int | None
    """Resolved markets that settled at a non-zero realized P&L: the win-rate denominator. At most markets_resolved; the
    difference is markets settled at exactly zero or with an unknown P&L. Additive; null only on a summary cached before
    the field existed."""

    as_of: RFC3339DateTime | None
    """RFC3339 freshness of the served OPEN-position data: the trader's latest /positions snapshot, else the last
    completed sync. The snapshot advances ONLY open positions, so read this as the open-position freshness clock -- the
    resolved/closed aggregates on this same summary (markets_resolved, resolved_win_rate) advance only on a full sync.
    The value is the /positions snapshot instant when one exists, so it is typically at or just before the trader-level
    last sync on a normal sync, and can be AFTER it while the active-view loop refreshes open positions between full
    syncs. This clock does not establish native accounting freshness. Always present on the wire (serialized as JSON
    null when the trader has neither a snapshot nor a sync); never omitted."""


class PositionSummaryDict(TypedDict):
    markets_total: int | None
    markets_synced: int
    markets_pruned: int
    markets_unstored: int
    markets_combo: int
    markets_resolved: int
    markets_open: int
    sync_coverage: float
    synced_realized_pnl: float
    total_realized_pnl: float
    unrealized_mtm: float
    cost_basis_locked: float
    resolved_win_rate: float | None
    resolved_wins: int | None
    resolved_decided: int | None
    as_of: RFC3339DateTime | None
