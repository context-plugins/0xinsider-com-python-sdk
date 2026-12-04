from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.basis0_xinsider_com_traders_api import Basis0XinsiderComTradersApiOrStr


class Realized(SdkBaseModel):
    """How the daily series adds up to the wallet's Sports P&L, full precision: dated_pnl + undated_pnl = realized_pnl.
    null while series_status is pending, and for a wallet that traded no sports or esports market or trades only combos,
    which has no record (#30589, #30657, #30637)."""

    model_config = ConfigDict(extra="forbid")

    basis: Basis0XinsiderComTradersApiOrStr
    """The rule behind realized_pnl, the same basis as pnl.in_scope.basis on GET /api/v1/trader/{address}."""

    realized_pnl: float | None
    """The wallet's Sports P&L: pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}. null when the wallet has no
    published realized figure."""

    dated_pnl: float
    """The sum of every day's daily_change over the full history, whatever from/to say."""

    undated_pnl: float | None
    """realized_pnl less dated_pnl. realized_pnl starts from Polymarket's figures under either basis (its sports and
    esports figures, or its published figure for the whole wallet split by cost) and the days from the per-market
    record, so undated_pnl holds the wallet's share of Polymarket rebates, the in-scope part of the neg-risk conversion
    correction, any market with no trade date, and the difference between Polymarket's figure and the per-market record,
    which on some wallets is most of it. null exactly when realized_pnl is."""


class RealizedDict(TypedDict):
    basis: Basis0XinsiderComTradersApiOrStr
    realized_pnl: float | None
    dated_pnl: float
    undated_pnl: float | None
