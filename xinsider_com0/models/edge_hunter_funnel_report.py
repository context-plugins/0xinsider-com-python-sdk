from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .edge_hunter_sport_funnel_report import EdgeHunterSportFunnelReport, EdgeHunterSportFunnelReportDict


class EdgeHunterFunnelReport(SdkBaseModel):
    """Per-sport accountable funnel for the full observation snapshot, returned on every page."""

    sports: list[EdgeHunterSportFunnelReport]


class EdgeHunterFunnelReportDict(TypedDict):
    sports: list[EdgeHunterSportFunnelReportDict]
