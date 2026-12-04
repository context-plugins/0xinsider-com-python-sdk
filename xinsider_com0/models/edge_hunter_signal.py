from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .edge_hunter_category_skill_edge_hunter_signal import (
    EdgeHunterCategorySkillEdgeHunterSignal,
    EdgeHunterCategorySkillEdgeHunterSignalDict,
)
from .edge_hunter_price import EdgeHunterPrice, EdgeHunterPriceDict
from .enums.piled_outcome_index_edge_hunter_signal import PiledOutcomeIndexEdgeHunterSignalOrInt
from .enums.top_grade import TopGradeOrStr


class EdgeHunterSignal(SdkBaseModel):
    """Backed-side analytics, token identity, frozen ranked_at and aggregate category evidence from the ranked snapshot,
    plus a separately dated current quote. Scores rank attention; they are not probabilities or order instructions."""

    piled_side: str | None
    piled_outcome_index: PiledOutcomeIndexEdgeHunterSignalOrInt
    sharp_pct: float | None
    """Fraction of graded money on the backed side, not a percentage from 0 to 100."""

    backed_sharp_usd: float
    s_count: int
    a_count: int
    b_count: int
    graded_holders: int
    top_grade: TopGradeOrStr | None
    smart_score: float | None
    net_side: str | None
    conviction_score: float
    one_way_holder_count: int | None
    hedged_holder_count: int | None
    one_way_graded_usd: float | None
    directional_confidence: float | None
    directional_rank_score: float
    current_price: EdgeHunterPrice | None
    token_id: str | None
    """Frozen provider CLOB token ID for the backed outcome. Null when unavailable; matches
    outcomes[piled_outcome_index].token_id when the shared provider context is available."""

    ranked_at: RFC3339DateTime
    """UTC computation time copied from this ranked row's frozen signal_created_at. It dates the ranking, not the
    separately observed quote, metadata writer, or wallet entry."""

    category_skill: EdgeHunterCategorySkillEdgeHunterSignal
    """Existing aggregate category evidence copied from the same ranked snapshot. Read its status, coverage and own
    clocks; it never changes admission or ordering and is not a predicted return."""


class EdgeHunterSignalDict(TypedDict):
    piled_side: str | None
    piled_outcome_index: PiledOutcomeIndexEdgeHunterSignalOrInt
    sharp_pct: float | None
    backed_sharp_usd: float
    s_count: int
    a_count: int
    b_count: int
    graded_holders: int
    top_grade: TopGradeOrStr | None
    smart_score: float | None
    net_side: str | None
    conviction_score: float
    one_way_holder_count: int | None
    hedged_holder_count: int | None
    one_way_graded_usd: float | None
    directional_confidence: float | None
    directional_rank_score: float
    current_price: EdgeHunterPriceDict | None
    token_id: str | None
    ranked_at: RFC3339DateTime
    category_skill: EdgeHunterCategorySkillEdgeHunterSignalDict
