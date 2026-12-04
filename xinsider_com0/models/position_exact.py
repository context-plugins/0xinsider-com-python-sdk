from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .exact_decimal import ExactDecimal, ExactDecimalDict
from .exact_decimal_position_exact import ExactDecimalPositionExact, ExactDecimalPositionExactDict


class PositionExact(SdkBaseModel):
    """Lossless position atoms from ``wallet_positions``. ``shares`` and ``current_value_usd`` are required when this
    object is present; other source values are omitted when the mirror has no verified value."""

    shares: ExactDecimal
    """A lossless decimal atom rendered from the canonical NUMERIC or provider value. The value is a decimal string and
    must be parsed with a decimal library; it is never a display string and must not be converted through a binary
    float. ``scale`` is the source decimal scale. The field is omitted when its source is unavailable."""

    cost_basis_usd: Optional[ExactDecimal] = UNSET
    """A lossless decimal atom rendered from the canonical NUMERIC or provider value. The value is a decimal string and
    must be parsed with a decimal library; it is never a display string and must not be converted through a binary
    float. ``scale`` is the source decimal scale. The field is omitted when its source is unavailable."""

    avg_price: Optional[ExactDecimalPositionExact] = UNSET
    """Exact derived price: ``wallet_positions.cost_basis_usd / wallet_positions.shares``."""

    current_value_usd: ExactDecimal
    """A lossless decimal atom rendered from the canonical NUMERIC or provider value. The value is a decimal string and
    must be parsed with a decimal library; it is never a display string and must not be converted through a binary
    float. ``scale`` is the source decimal scale. The field is omitted when its source is unavailable."""

    initial_value_usd: Optional[ExactDecimal] = UNSET
    """A lossless decimal atom rendered from the canonical NUMERIC or provider value. The value is a decimal string and
    must be parsed with a decimal library; it is never a display string and must not be converted through a binary
    float. ``scale`` is the source decimal scale. The field is omitted when its source is unavailable."""

    cash_pnl: Optional[ExactDecimal] = UNSET
    """A lossless decimal atom rendered from the canonical NUMERIC or provider value. The value is a decimal string and
    must be parsed with a decimal library; it is never a display string and must not be converted through a binary
    float. ``scale`` is the source decimal scale. The field is omitted when its source is unavailable."""

    realized_pnl: Optional[ExactDecimal] = UNSET
    """A lossless decimal atom rendered from the canonical NUMERIC or provider value. The value is a decimal string and
    must be parsed with a decimal library; it is never a display string and must not be converted through a binary
    float. ``scale`` is the source decimal scale. The field is omitted when its source is unavailable."""


class PositionExactDict(TypedDict):
    shares: ExactDecimalDict
    cost_basis_usd: NotRequired[ExactDecimalDict]
    avg_price: NotRequired[ExactDecimalPositionExactDict]
    current_value_usd: ExactDecimalDict
    initial_value_usd: NotRequired[ExactDecimalDict]
    cash_pnl: NotRequired[ExactDecimalDict]
    realized_pnl: NotRequired[ExactDecimalDict]
