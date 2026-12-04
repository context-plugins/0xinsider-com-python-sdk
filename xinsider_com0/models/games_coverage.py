from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GamesCoverage(SdkBaseModel):
    """What this deployment covers, published with every page so a client never has to guess whether an empty list means
    no games or no coverage."""

    sports: list[str]
    """Canonical sport buckets served, sorted."""

    leagues: list[str]
    """League tags served, sorted. EuroLeague is euroleague under the Basketball sport bucket."""

    sources_unavailable: list[str]
    """Scopes whose source half was unavailable for this read, as <sport>:<half>. Empty means every scope answered."""


class GamesCoverageDict(TypedDict):
    sports: list[str]
    leagues: list[str]
    sources_unavailable: list[str]
