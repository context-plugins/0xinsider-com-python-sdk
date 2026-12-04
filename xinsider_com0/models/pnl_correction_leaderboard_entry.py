from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PnlCorrectionLeaderboardEntry(SdkBaseModel):
    """Deprecated since 2026-10-27 and never sent. It was the neg-risk conversion correction to the wallet-wide
    realized_pnl (#29971). Its sports and esports part is inside in_scope.realized_pnl."""

    basis: Literal["neg_risk_conversion_v1"] = "neg_risk_conversion_v1"
    """The correction method."""

    amount: float
    """The correction in USD. Negative when Polymarket overstates the wallet."""

    realized: Optional[float] = UNSET
    """Polymarket's net realized P&L plus amount. Since 2026-10-22 the grade reads this figure's sports and esports
    share. Omitted when Polymarket's figure is."""

    net_total: Optional[float] = UNSET
    """Polymarket's net total P&L over every Polymarket market of the wallet, plus amount. Omitted when Polymarket's
    figure is, and on leaderboard entries."""

    as_of: RFC3339DateTime
    """The newest measurement among the measured markets."""

    markets_measured: int
    """Neg-risk markets whose measurement amount sums."""

    markets_excluded: Optional[int] = UNSET
    """Measured neg-risk markets left out because shares moved in or out of the wallet by direct transfer; they keep
    Polymarket's figure. Omitted when none."""


class PnlCorrectionLeaderboardEntryDict(TypedDict):
    basis: Literal["neg_risk_conversion_v1"]
    amount: float
    realized: NotRequired[float]
    net_total: NotRequired[float]
    as_of: RFC3339DateTime
    markets_measured: int
    markets_excluded: NotRequired[int]
