from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TraderPnlInScopeLeaderboardEntry(SdkBaseModel):
    """Additive (#27859): the wallet's sports and esports record, the same object as GET /api/v1/trader/{address}
    pnl.in_scope, as of the leaderboard's last refresh. The 0xinsider leaderboard page shows and sorts by
    in_scope.realized_pnl and in_scope.win_rate. Omitted until 0xinsider has computed the wallet's record; absent means
    not computed yet, never zero."""

    basis: str
    """The rule behind realized_pnl: polymarket_sports_esports_v1 (Polymarket's sports and esports category figures plus
    apportioned rebates) or sports_esports_split_v1 (the published realized figure split by cost). A new value means the
    rule changed; compare figures only within one basis."""

    realized_pnl: float | None
    """Sports and esports realized P&L in USD, display-safe. null when the split basis has no published realized figure
    to split."""

    markets: int
    """Sports and esports markets the wallet has traded, any status."""

    markets_resolved: int
    """Of those, the markets that have resolved."""

    win_rate: float | None
    """Share of decided sports and esports markets the wallet won, 0 to 1. null with no decided market."""

    markets_out_of_scope: int
    """The wallet's markets outside sports and esports, which 0xinsider no longer lists: those it still stores, those
    whose rows it deleted and counted, and those of other categories first traded since 2026-10-26, which it does not
    store and counts as the wallet syncs (#30165)."""

    as_of: RFC3339DateTime
    """When the record behind these figures was computed."""


class TraderPnlInScopeLeaderboardEntryDict(TypedDict):
    basis: str
    realized_pnl: float | None
    markets: int
    markets_resolved: int
    win_rate: float | None
    markets_out_of_scope: int
    as_of: RFC3339DateTime
