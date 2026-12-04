from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class QualifyingExpert(SdkBaseModel):
    """Optional recorded specialist facts on a full response. These describe the trader, not the pick's win probability.
    Omitted when no recorded specialist is available."""

    address: str
    """Trader wallet address."""

    name: str | None
    """Provider display name, or null for an unnamed wallet."""

    grade: str | None
    """Recorded trader grade. Public V1 preserves its S/A compatibility projection."""

    canonical_category: str
    """The canonical sport bucket the win rate was measured over (for example Basketball). Can be BROADER than the
    pick's display_category, which names an exact league such as NBA — label the rate with this field, never with
    display_category."""

    win_rate: float | None
    """Share of the trader’s resolved markets in canonical_category with positive realized P&L, as a 0..1 fraction. Null
    when not measured. This is a trader statistic, not the pick’s probability of winning."""

    n_resolved: int | None
    """Number of resolved markets behind win_rate; null when not measured."""

    position_usd: float
    """Recorded Polymarket position value on the backed outcome, in USD. It can change after this snapshot."""

    opposite_position_usd: Optional[float] = UNSET
    """Recorded position value on the other outcome of this market, in USD. Omitted when not recorded; zero is a
    measured value."""

    stats_computed_at: RFC3339DateTime
    """Timestamp of the recorded trader statistics."""


class QualifyingExpertDict(TypedDict):
    address: str
    name: str | None
    grade: str | None
    canonical_category: str
    win_rate: float | None
    n_resolved: int | None
    position_usd: float
    opposite_position_usd: NotRequired[float]
    stats_computed_at: RFC3339DateTime
