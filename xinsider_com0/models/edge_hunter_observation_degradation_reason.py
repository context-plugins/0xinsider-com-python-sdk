from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.reason0_xinsider_com_markets_api import Reason0XinsiderComMarketsApiOrStr


class EdgeHunterObservationDegradationReason(SdkBaseModel):
    """One observed cause of operational degradation in the canonical all-sports observation generation. Reasons are
    independent of the one-terminal-per-input funnel and remain unchanged through category, cohort and selector
    projection. Intentional capacity limits and an unconfigured upcoming source are not degradation reasons."""

    reason: Reason0XinsiderComMarketsApiOrStr
    """Recorded producer cause. holder_scan_incomplete is retired and no longer emitted: the one-page holder read is an
    intentional bound, disclosed by each row's holder_scan_complete and by coverage.incomplete_holder_markets, and it
    does not degrade a generation. directional_unavailable can accompany an emitted wider_holder row; live_source_stale
    means provider live evidence exceeded its freshness bound. Other values identify reconciliation, applicable
    board-source or terminal failure evidence."""

    sport: str | None
    """Canonical sport for the recorded cause; null only for generation-wide evidence without a sport attribution."""


class EdgeHunterObservationDegradationReasonDict(TypedDict):
    reason: Reason0XinsiderComMarketsApiOrStr
    sport: str | None
