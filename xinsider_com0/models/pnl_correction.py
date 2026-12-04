from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PnlCorrection(SdkBaseModel):
    """A derived 0xinsider correction to Polymarket's P&L, never a Polymarket value. Polymarket misbooks neg-risk
    conversions, in both directions: it puts cost on placeholder YES outcomes minted by a conversion and never books it
    as a loss (negative amount), and its position records leave out shares the wallet really got, such as YES minted by
    a conversion, so it books no P&L on them (positive amount). Per neg-risk market the wallet converted in, 0xinsider
    measures Polymarket's own activity cash against the sum of its position P&L, and sums the difference over every
    measured market whose shares did not move by direct transfer: transferred shares have no activity row, so such a
    market keeps Polymarket's figure and is counted in markets_excluded. It is published once every neg-risk market with
    a sports or esports event that the wallet converted in is measured and checked for transfers, and stays as last
    published until then; a market with no sports or esports event is not measured, and counts only when it was measured
    before (on the trader body, pnl.correction_pending says so); a sum under $1 either way publishes nothing. The body's
    own P&L fields keep Polymarket's figures; this object adds the amount and the corrected figures. Money is truncated
    toward zero to cents."""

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


class PnlCorrectionDict(TypedDict):
    basis: Literal["neg_risk_conversion_v1"]
    amount: float
    realized: NotRequired[float]
    net_total: NotRequired[float]
    as_of: RFC3339DateTime
    markets_measured: int
    markets_excluded: NotRequired[int]
