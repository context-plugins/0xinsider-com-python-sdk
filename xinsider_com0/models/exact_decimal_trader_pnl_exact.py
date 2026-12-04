from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExactDecimalTraderPnlExact(SdkBaseModel):
    """Native Polymarket realized P&L plus credited maker and taker rebates, with fees included, from the trusted
    matching ``trader_trading_pnl.net_realized_pnl`` snapshot."""

    value: str
    """Plain decimal text at full source precision, including a minus sign for negative values and trailing zeros when
    the source scale carries them. Parse as an arbitrary-precision decimal."""

    unit: str
    """Unit of the value, such as ``USD``, ``USD/share``, or ``shares``."""

    scale: int
    """Number of digits after the decimal point in ``value``'s source atom."""

    basis: str
    """Backend-owned source or derivation basis. Treat it as provenance, not as a display label."""


class ExactDecimalTraderPnlExactDict(TypedDict):
    value: str
    unit: str
    scale: int
    basis: str
