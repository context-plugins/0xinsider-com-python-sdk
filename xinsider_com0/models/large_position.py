from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .holding import Holding, HoldingDict
from .market0_xinsider_com_large_positions_api import (
    Market0XinsiderComLargePositionsApi,
    Market0XinsiderComLargePositionsApiDict,
)
from .trader0_xinsider_com_large_positions_api import (
    Trader0XinsiderComLargePositionsApi,
    Trader0XinsiderComLargePositionsApiDict,
)


class LargePosition(SdkBaseModel):
    id: str
    """Composite prefixed ID ``pos_<wallet>:<condition_id>:<outcome_index>``."""

    platform: Literal["polymarket"] = "polymarket"
    """Provider discriminator. Always polymarket."""

    total_size_usd: Optional[float] = UNSET
    """Provider currentValue in USD for the outcome named by outcome_label / token_id, and for that outcome only. An
    absent key means the provider supplied no value for this leg, not a zero position. combined_value_usd carries the
    wallet's whole-market total."""

    position_unrealized_pnl: Optional[float] = UNSET
    """Provider unrealized mark-to-market P&L (Polymarket cashPnl) for that same one outcome. An absent key means
    unavailable, not break-even."""

    combined_value_usd: Optional[float] = UNSET
    """The wallet's currentValue across every outcome it holds in this market. Equals total_size_usd unless is_two_sided
    is true, and is the value the feed ranked this row by."""

    combined_unrealized_pnl: Optional[float] = UNSET
    """The wallet's unrealized P&L across every outcome it holds in this market. Equals position_unrealized_pnl unless
    is_two_sided is true."""

    is_two_sided: bool
    """Whether the wallet holds shares on both outcomes of this market."""

    holdings: list[Holding]
    """Every outcome the wallet holds, primary first. holdings[0] restates the top-level per-outcome fields; a further
    entry is a leg those fields do not describe. No amount here is a share-proportional slice of a both-sides total."""

    share_count: float
    """Live share count for this position."""

    avg_entry_price: Optional[float] = UNSET
    """Volume-weighted entry price."""

    current_price: Optional[float] = UNSET
    """Latest provider mark price for the position's token."""

    outcome_label: Optional[str] = UNSET
    """Backend-resolved outcome label (provider outcome, else Yes/No from the binary index)."""

    token_id: str | None
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for this outcome; null when unavailable (e.g.
    unsynced markets)."""

    event_leg_count: int
    """Legs collapsed into this representative row for one (wallet, event, outcome side) group. 1 means standalone."""

    event_total_value_usd: Optional[float] = UNSET
    """Sum of the collapsed sibling legs' own holding values for this (wallet, event) group; equals total_size_usd when
    event_leg_count = 1, and omitted when any member's value is unknown."""

    first_seen_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    trader: Trader0XinsiderComLargePositionsApi
    market: Market0XinsiderComLargePositionsApi


class LargePositionDict(TypedDict):
    id: str
    platform: Literal["polymarket"]
    total_size_usd: NotRequired[float]
    position_unrealized_pnl: NotRequired[float]
    combined_value_usd: NotRequired[float]
    combined_unrealized_pnl: NotRequired[float]
    is_two_sided: bool
    holdings: list[HoldingDict]
    share_count: float
    avg_entry_price: NotRequired[float]
    current_price: NotRequired[float]
    outcome_label: NotRequired[str]
    token_id: str | None
    event_leg_count: int
    event_total_value_usd: NotRequired[float]
    first_seen_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    trader: Trader0XinsiderComLargePositionsApiDict
    market: Market0XinsiderComLargePositionsApiDict
