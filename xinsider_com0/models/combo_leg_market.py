from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.source import SourceOrStr


class ComboLegMarket(SdkBaseModel):
    source: SourceOrStr
    """Source of the leg facts."""

    condition_id: str
    """Full binary CTF condition ID for this leg."""

    title: str | None
    slug: str | None
    event_slug: str | None
    polymarket_url: Optional[str] = UNSET
    """Provider-resolved URL including the referral tag."""

    outcome_label: str | None
    image: str | None
    category: str | None
    winning_outcome: int | None
    """Provider outcome index; negative sentinels describe void or unresolved states."""

    resolved_at: RFC3339DateTime | None
    market_closed: bool | None
    """A closed market may still have no terminal outcome."""

    pick_price_daily: float | None
    """Stored daily price for this leg outcome token; not a live quote."""

    pick_price_as_of: RFC3339DateTime | None
    """Observation time of the stored daily price."""

    pick_price_age_days: int | None
    """Whole days since the stored daily bucket."""

    provider_leg_status: str | None
    """Unmodified provider leg status when available."""


class ComboLegMarketDict(TypedDict):
    source: SourceOrStr
    condition_id: str
    title: str | None
    slug: str | None
    event_slug: str | None
    polymarket_url: NotRequired[str]
    outcome_label: str | None
    image: str | None
    category: str | None
    winning_outcome: int | None
    resolved_at: RFC3339DateTime | None
    market_closed: bool | None
    pick_price_daily: float | None
    pick_price_as_of: RFC3339DateTime | None
    pick_price_age_days: int | None
    provider_leg_status: str | None
