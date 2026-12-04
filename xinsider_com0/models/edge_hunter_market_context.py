from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class EdgeHunterMarketContext(SdkBaseModel):
    """Metadata frozen with the read generation. Values are nullable when the provider/canonical source has no value; no
    title-based inference or current-clock fallback."""

    league: str | None
    """Normalized machine/provider league identity. Known wire/tag aliases normalize; other provider identities match
    exact lowercase keys."""

    series_slug: str | None
    """Exact provider series slug, usable in series_slugs selection."""

    market_type: str | None
    """Exact provider sports_market_type, usable in market_types selection."""

    metadata_updated_at: RFC3339DateTime | None
    """Exact local canonical metadata writer market_canonical.updated_at. This is not a provider observation clock; null
    means unavailable."""


class EdgeHunterMarketContextDict(TypedDict):
    league: str | None
    series_slug: str | None
    market_type: str | None
    metadata_updated_at: RFC3339DateTime | None
