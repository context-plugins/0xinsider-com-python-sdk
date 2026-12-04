from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .edge_hunter_row import EdgeHunterRow, EdgeHunterRowDict
from .enums.directional_source_edge_hunter_board import DirectionalSourceEdgeHunterBoardOrStr
from .enums.min_grade0_xinsider_com_markets_api import (
    MinGrade0XinsiderComMarketsApi,
    MinGrade0XinsiderComMarketsApiOrStr,
)
from .enums.ranking_source_edge_hunter_board import RankingSourceEdgeHunterBoardOrStr


class EdgeHunterBoard(SdkBaseModel):
    """The full Max-only Edge Hunter board. Defaults cover all sports and esports with B grade floor, 48-hour horizon
    and at most 30 rows; common selections, legacy category, min_grade and limit narrow that projection. No pagination
    or ETag. Rows add frozen market_context discovery metadata."""

    as_of: RFC3339DateTime
    """When the ranked snapshot was computed. Date current quotes with their own ts values."""

    horizon_hours: int
    min_grade: MinGrade0XinsiderComMarketsApiOrStr = MinGrade0XinsiderComMarketsApi.B
    """Requested holder-presence grade floor, S/A/B. A holder at that grade or better admits the row; other holders
    remain visible."""

    ranking_source: RankingSourceEdgeHunterBoardOrStr
    """live uses the current graded holder pile; db_only is a weaker stored-data fallback."""

    directional_source: DirectionalSourceEdgeHunterBoardOrStr
    """degraded means directional enrichment was unavailable."""

    cached_age_seconds: int | None
    viewer: Literal["max"] = "max"
    free_rank: int | None
    """Always null: Edge Hunter has no free signal slot."""

    total: int
    """Ranked rows after normalized selections and grade filtering, before the view-specific limit cap."""

    rows: list[EdgeHunterRow]


class EdgeHunterBoardDict(TypedDict):
    as_of: RFC3339DateTime
    horizon_hours: int
    min_grade: MinGrade0XinsiderComMarketsApiOrStr
    ranking_source: RankingSourceEdgeHunterBoardOrStr
    directional_source: DirectionalSourceEdgeHunterBoardOrStr
    cached_age_seconds: int | None
    viewer: Literal["max"]
    free_rank: int | None
    total: int
    rows: list[EdgeHunterRowDict]
