from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel


class Anchor(SdkBaseModel):
    """The last daily point strictly before ``from``: the cumulative baseline the window was cut away from. null when
    the request set no lower bound, or when the window starts at or before the first stored point and the slice already
    begins at the start of the history. Cumulative values in ``entries`` and ``drawdown`` are never rebased to the
    window, so this is the figure to subtract for a window-relative change."""

    model_config = ConfigDict(extra="forbid")

    date: Date
    cumulative_profit: float | None
    """Cumulative profit carried into the window; null when the stored point has none, the same nullability
    entries[].cumulative_profit has."""

    total_pnl: float | None
    """Cumulative total P&L carried into the window; null on the same terms."""

    drawdown: float | None
    """Underwater value at the anchor date; null when that date has no drawdown point, which happens exactly when its
    cumulative_profit is null. The running peak behind the window is cumulative_profit minus drawdown (drawdown is zero
    or negative)."""


class AnchorDict(TypedDict):
    date: Date
    cumulative_profit: float | None
    total_pnl: float | None
    drawdown: float | None
