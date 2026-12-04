from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .exact_decimal_trader_pnl_exact import ExactDecimalTraderPnlExact, ExactDecimalTraderPnlExactDict


class TraderPnlExactPnl(SdkBaseModel):
    """Deprecated since 2026-10-27 and never sent: its one member was the lossless counterpart of the retired
    pnl.realized (#29830)."""

    realized: ExactDecimalTraderPnlExact
    """Native Polymarket realized P&L plus credited maker and taker rebates, with fees included, from the trusted
    matching ``trader_trading_pnl.net_realized_pnl`` snapshot."""


class TraderPnlExactPnlDict(TypedDict):
    realized: ExactDecimalTraderPnlExactDict
