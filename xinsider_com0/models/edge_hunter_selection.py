from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.kind_sports import KindSportsOrStr


class EdgeHunterSelection(SdkBaseModel):
    """Normalized requested selection axes. Only requested axes appear; omitted for unselected defaults. Arrays are
    nonempty, sorted and deduplicated. OR within an axis, AND across axes."""

    kind: Optional[KindSportsOrStr] = UNSET
    category: Optional[str] = UNSET
    """Resolved legacy canonical bucket or non_sport for an unmappable category."""

    sports: Optional[list[str]] = UNSET
    """Canonical sport buckets, including Esports and Table Tennis, matched case-insensitively. Unknown names and league
    aliases such as NFL are rejected in sports; use category for legacy bucket aliases or leagues for exact league
    selection. Omission covers every sport admitted by the selected view."""

    leagues: Optional[list[str]] = UNSET
    """Normalized machine/provider league identities, such as nfl, cfb, nba, epl, cs2, lol, dota2 or valorant. Known
    wire/tag aliases normalize; other provider keys match exact lowercase identity. This is separate from category:
    category=NFL selects Football, while leagues=nfl selects NFL only. Read market_context.league for authoritative
    values."""

    market_types: Optional[list[str]] = UNSET
    """Exact provider sports_market_type values. This is an open provider taxonomy, distinct from exact market IDs. Read
    market_context.market_type; missing selected metadata excludes the row."""

    condition_ids: Optional[list[str]] = UNSET
    """Exact market selections. Raw provider condition IDs and the existing mkt_-prefixed aliases normalize to raw IDs.
    Unknown well-formed IDs return an empty result."""

    event_slugs: Optional[list[str]] = UNSET
    """Exact provider event slugs. Use event_slug returned on the row; no title or slug-prefix guessing."""

    series_slugs: Optional[list[str]] = UNSET
    """Exact provider series slugs. Read market_context.series_slug; a missing selected series excludes the row."""


class EdgeHunterSelectionDict(TypedDict):
    kind: NotRequired[KindSportsOrStr]
    category: NotRequired[str]
    sports: NotRequired[list[str]]
    leagues: NotRequired[list[str]]
    market_types: NotRequired[list[str]]
    condition_ids: NotRequired[list[str]]
    event_slugs: NotRequired[list[str]]
    series_slugs: NotRequired[list[str]]
