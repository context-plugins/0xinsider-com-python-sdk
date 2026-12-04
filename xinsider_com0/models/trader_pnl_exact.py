from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .exact_decimal_trader_pnl_exact import ExactDecimalTraderPnlExact, ExactDecimalTraderPnlExactDict


class TraderPnlExact(SdkBaseModel):
    """Deprecated since 2026-10-27 and never sent: pnl.exact held the lossless counterpart of the retired wallet-wide
    pnl.realized (#29830). The member shape below is what the object held before; it is kept so existing type
    declarations still compile."""

    realized: ExactDecimalTraderPnlExact
    """Native Polymarket realized P&L plus credited maker and taker rebates, with fees included, from the trusted
    matching ``trader_trading_pnl.net_realized_pnl`` snapshot."""


class TraderPnlExactDict(TypedDict):
    realized: ExactDecimalTraderPnlExactDict
