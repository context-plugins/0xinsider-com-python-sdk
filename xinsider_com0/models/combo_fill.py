from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .combo_leg import ComboLeg, ComboLegDict
from .enums.action import ActionOrStr
from .enums.status import StatusOrStr
from .enums.trader_grade import TraderGradeOrStr


class ComboFill(SdkBaseModel):
    id: str
    """Stable fill identity."""

    block_number: int
    log_index: int
    block_timestamp: RFC3339DateTime
    tx_hash: str
    trader: str | None
    """Taker wallet address."""

    trader_name: str | None
    trader_grade: TraderGradeOrStr | None
    last_traded_at: RFC3339DateTime | None
    """Recorded wallet-wide trade time."""

    action: ActionOrStr
    condition_id: str
    """Combo identifier: 0x followed by 62 lowercase hex characters. This differs from a binary market condition ID."""

    outcome_index: int
    """0 is YES, 1 is NO."""

    shares: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    collateral_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    price: str | None
    """Execution price for the traded outcome; null for a zero-share event."""

    price_yes: str | None
    """Execution price normalized to YES."""

    fee_usdc: str
    """Exact decimal string from the stored chain or SQL value; preserve precision until display."""

    leg_count: int | None
    status: StatusOrStr
    """Result of the YES conjunction, independent of the wallet side or its P&L."""

    status_reason: str | None
    won_legs: int
    payout_multiplier: str | None
    """Shares per dollar at execution; not a forecast or guaranteed return."""

    legs: list[ComboLeg]


class ComboFillDict(TypedDict):
    id: str
    block_number: int
    log_index: int
    block_timestamp: RFC3339DateTime
    tx_hash: str
    trader: str | None
    trader_name: str | None
    trader_grade: TraderGradeOrStr | None
    last_traded_at: RFC3339DateTime | None
    action: ActionOrStr
    condition_id: str
    outcome_index: int
    shares: str
    collateral_usdc: str
    price: str | None
    price_yes: str | None
    fee_usdc: str
    leg_count: int | None
    status: StatusOrStr
    status_reason: str | None
    won_legs: int
    payout_multiplier: str | None
    legs: list[ComboLegDict]
