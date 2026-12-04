from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pnl_correction_pnl import PnlCorrectionPnl, PnlCorrectionPnlDict
from .trader_pnl_exact_pnl import TraderPnlExactPnl, TraderPnlExactPnlDict
from .trader_pnl_in_scope_pnl import TraderPnlInScopePnl, TraderPnlInScopePnlDict


class Pnl(SdkBaseModel):
    total: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was Polymarket's all-time leaderboard P&L, which covered every
    Polymarket market of the wallet, and wallet figures cover sports and esports markets only (#29830). Read
    pnl.in_scope.realized_pnl."""

    net_total: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was Polymarket's net total P&L over every Polymarket market of the
    wallet, and wallet figures cover sports and esports markets only (#29830). Read pnl.in_scope.realized_pnl."""

    correction: Optional[PnlCorrectionPnl] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was the neg-risk conversion correction to the wallet-wide
    pnl.net_total and pnl.realized (#29830). Its sports and esports part is inside pnl.in_scope.realized_pnl."""

    correction_pending: Optional[bool] = UNSET
    """true while 0xinsider is still checking some of the wallet's converted neg-risk markets with a sports or esports
    event (not yet measured, measured and not yet checked for transfers, or its latest reads keep failing), so the
    correction's part inside pnl.in_scope.realized_pnl may change, or arrive where none is published yet. Omitted
    otherwise."""

    realized: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was native Polymarket realized P&L over every Polymarket market of
    the wallet, and wallet figures cover sports and esports markets only (#29830). Read pnl.in_scope.realized_pnl."""

    unrealized: Optional[float] = UNSET
    """Unrealized P&L in USD of the wallet's open positions on its synced markets, from the open-position aggregate
    (dated by the positions data_quality group). Since 2026-10-27 (#29366) a wallet that holds a sports or esports
    market has only sports and esports markets synced, so this covers those positions; before, it covered every
    Polymarket market. A wallet with no sports or esports market can still carry older markets of other categories until
    they are deleted."""

    exact: Optional[TraderPnlExactPnl] = UNSET
    """Deprecated since 2026-10-27 and never sent: its one member was the lossless counterpart of the retired
    pnl.realized (#29830)."""

    in_scope: Optional[TraderPnlInScopePnl] = UNSET
    """Additive (#27311): the wallet's sports and esports record, the figure the 0xinsider profile headlines, dated by
    the sports_record data_quality group. Omitted until 0xinsider has computed the wallet's record; absent means not
    computed yet, never zero. Also omitted for a wallet that traded no sports or esports market, which never gets a
    record: then stats.markets_traded is 0 and the sports_record group is partial with owner traders.last_synced (since
    2026-10-29, #30589, #30657). Also omitted for a wallet that trades only combos and holds no single sports or esports
    market: the record counts single markets, so it has none, stats.markets_traded and stats.win_rate are omitted, and
    the sports_record group is partial with owner traders.last_synced (since 2026-10-29, #30637). Since 2026-10-27 it is
    the wallet's only P&L figure besides pnl.unrealized (#29830)."""


class PnlDict(TypedDict):
    total: NotRequired[float]
    net_total: NotRequired[float]
    correction: NotRequired[PnlCorrectionPnlDict]
    correction_pending: NotRequired[bool]
    realized: NotRequired[float]
    unrealized: NotRequired[float]
    exact: NotRequired[TraderPnlExactPnlDict]
    in_scope: NotRequired[TraderPnlInScopePnlDict]
