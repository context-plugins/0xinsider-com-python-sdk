from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PickLeadBacker(SdkBaseModel):
    """Recorded lead wallet facts on a full response when available. Position and category history are frozen at
    publication; they are not live balances or pick win probabilities."""

    address: str
    """Lead trader wallet address."""

    name: str | None
    """Recorded provider display name."""

    grade: str
    """Trader grade recorded at publication."""

    category: str
    """Canonical sport of the recorded directional history."""

    position_usd: float
    """Provider-reported position value on the backed outcome at publication, in USD. It is the gross value on that
    outcome and does not subtract shares the wallet held on the other outcome; see net_position_usd. It is not the entry
    cost or a live balance."""

    net_position_usd: Optional[float] = UNSET
    """Net value of the lead's position toward the backed outcome at publication, in USD: shares held on the backed
    outcome minus shares held on the other outcome of the same market, valued at the backed outcome's provider price at
    publication. Present only when the wallet also held the other outcome; absent for a one-sided position, whose net
    equals position_usd. It is not a live balance."""

    position_observed_at: RFC3339DateTime
    """Start time of the provider position fetch used at publication. This conservative observation clock precedes
    completion; the position is not a live balance."""

    directional_event_count: int
    """Distinct directional events in the recorded category history."""

    profitable_event_count: int
    """Events with strictly positive native terminal P&L in the same frozen category sample as directional_event_count,
    realized_pnl_usd and roi. Multiple market positions in one event contribute one combined event result. Zero-profit
    events remain in directional_event_count but do not increase this count. This is a recorded wallet result, not a
    market win rate or the pick's win probability."""

    realized_pnl_usd: float
    """Realized P&L over the recorded directional category sample, in USD. Excludes open positions and later changes."""

    entry_basis_usd: float
    """Recorded entry basis of that directional sample, in USD; not a claim of complete trading costs or fees."""

    roi: float
    """Realized P&L divided by recorded entry basis, as a fraction: 0.10 means 10%. This is a wallet statistic, not a
    pick win probability."""

    max_realized_drawdown_usd: float
    """Peak-to-trough realized P&L drawdown after each event result in the recorded sample, in USD. Excludes intragame,
    unrealized, and account equity drawdown."""

    recorded_at: RFC3339DateTime
    """Timestamp when the directional history evidence was recorded, separate from the provider position snapshot
    clock."""


class PickLeadBackerDict(TypedDict):
    address: str
    name: str | None
    grade: str
    category: str
    position_usd: float
    net_position_usd: NotRequired[float]
    position_observed_at: RFC3339DateTime
    directional_event_count: int
    profitable_event_count: int
    realized_pnl_usd: float
    entry_basis_usd: float
    roi: float
    max_realized_drawdown_usd: float
    recorded_at: RFC3339DateTime
