from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .edge_hunter_category_skill import EdgeHunterCategorySkill, EdgeHunterCategorySkillDict
from .edge_hunter_market_context import EdgeHunterMarketContext, EdgeHunterMarketContextDict
from .enums.category_edge_hunter_ranked_signal import CategoryEdgeHunterRankedSignalOrStr
from .enums.net_side import NetSideOrStr
from .enums.top_grade_edge_hunter_ranked_signal import TopGradeEdgeHunterRankedSignalOrStr


class EdgeHunterRankedSignal(SdkBaseModel):
    """One ranked pre-game sports market where graded sharp money is piled on one side, with required-status category
    evidence from partial forward-observed Polymarket fills."""

    side: str | None
    """The side profitable wallets hold, as a provider-backed display label. Canonical spelling of piled_side (#16310),
    same value: when provider group context is unavailable it may remain a bare Yes/No/Over/Under, so do not use it
    alone as participant identity."""

    ranked_at: RFC3339DateTime
    """UTC time at which the snapshot that ranked this row was computed. Canonical spelling of signal_created_at
    (#16310), same value."""

    backing_score: float
    """Recorded side backing score; higher values indicate stronger backing."""

    side_share: float | None
    """Signed share of graded money on the side, (yes_usd - no_usd)/(yes_usd + no_usd) in [-1, 1] (side-yes positive,
    side-no negative). Canonical spelling of smart_score (#16309, #16310), same value."""

    condition_id: str
    """Polymarket condition id."""

    signal_created_at: RFC3339DateTime
    """UTC time at which the immutable signal snapshot was computed. Every row from one snapshot shares this value; it
    is not provider market creation time and is not rewritten at request time. Deprecated (#16310): ``ranked_at`` is the
    canonical spelling and carries the same value; this key stays on the wire."""

    token_id: str | None
    """Polymarket CLOB token id (ERC1155 asset id, decimal string) for the PILED outcome; null when unavailable."""

    category: CategoryEdgeHunterRankedSignalOrStr | None
    """Canonical sport bucket (e.g. Basketball, Tennis); null when the raw category has no canonical mapping."""

    raw_category: str | None
    """Raw provider category as stored (e.g. NBA, EPL)."""

    title: str | None
    event_slug: str | None
    game_start_time: RFC3339DateTime | None
    """Kickoff (UTC). In the future at SNAPSHOT time and within the requested horizon; because the response is served
    from a shared snapshot cached up to the ~180s TTL, a served kickoff can be up to ~180s in the past relative to the
    response time. Not a live guarantee that the game has not yet started."""

    piled_side: str | None
    """Nullable provider-backed piled-outcome display label. When provider group context is unavailable, it may remain a
    bare Yes/No/Over/Under; do not use it alone as participant identity. Deprecated (#16310): ``side`` is the canonical
    spelling and carries the same value; this key stays on the wire."""

    piled_outcome_index: int
    """Provider binary-column selector: 0 selects outcome_yes/token_id_yes; 1 selects outcome_no/token_id_no. It does
    not identify home/away or a participant. Use piled_side together with title/event context for display."""

    sharp_pct: float | None
    """Piled-side dollar concentration backed_usd / (yes_usd + no_usd), in (0.5, 1] for a real pile; null when there is
    no sharp USD."""

    backed_sharp_usd: float
    """Raw piled-side sharp-money USD."""

    s_count: int
    """S-grade graded holders on the piled side."""

    a_count: int
    """A-grade graded holders on the piled side."""

    b_count: int
    """B-grade graded holders on the piled side."""

    graded_holders: int
    """Piled-side graded holder count (s_count + a_count + b_count)."""

    top_grade: TopGradeEdgeHunterRankedSignalOrStr | None
    """Best grade present on the piled side; null when none."""

    smart_score: float | None
    """Canonical sharp-money score (yes_usd - no_usd)/(yes_usd + no_usd) in [-1, 1] (piled-yes positive, piled-no
    negative). Deprecated (#16310): ``side_share`` is the canonical spelling and carries the same value; this key stays
    on the wire."""

    volume: float | None
    """Cumulative provider taker volume in shares, not cash or dollars."""

    net_side: NetSideOrStr | None
    """Aggregate recent flow direction on the market; null when unavailable."""

    conviction_score: float
    """Recorded conviction score; higher values indicate stronger conviction."""

    one_way_holder_count: int | None
    """Piled-side graded holders read one-way: their fresh open legs across the signal game's markets (cross-market
    within the one game; moneyline+spread family only) all back the same team, or, when the market's holder scan was
    complete, Polymarket's currentValue shows no opposite leg on this market worth 10% of the backed leg and no fresh
    leg opposes it. Null when the directional read was not computed (no groupable game, no holder-level data on this
    ranking path, or the enrichment read failed) or classified nobody."""

    hedged_holder_count: int | None
    """Piled-side graded holders classified HEDGED across the game by fresh legs (they back two or more distinct teams).
    A wallet long both outcomes of this market is not one-way and not counted here. Null when the directional read was
    not computed or classified nobody."""

    one_way_graded_usd: float | None
    """Piled-side graded USD held by one-way wallets (share-weighted allocation of backed_sharp_usd). Null when the
    directional read was not computed or classified nobody."""

    directional_confidence: float | None
    """One-way fraction of the piled graded dollars, in [0, 1] -- the metric orthogonal to sharp_pct. Stale, unknown,
    hedged, and two-sided dollars dilute it toward zero (conservative). Null when the directional read was not computed
    or classified nobody."""

    directional_rank_score: float
    """Recorded side ordering score; higher values sort first."""

    category_skill: EdgeHunterCategorySkill
    """Category evidence over the full uncapped piled-side S/A/B holder allocation. It never changes signal membership,
    ordering, routing, or sizing."""

    rank: int
    """1-based rank within the (min_grade-filtered) ranked result."""

    market_context: EdgeHunterMarketContext | None
    """Required nullable frozen metadata context. Null only during the legacy-generation transition; selected reads
    require sidecar readiness and fail closed with 503 instead."""


class EdgeHunterRankedSignalDict(TypedDict):
    side: str | None
    ranked_at: RFC3339DateTime
    backing_score: float
    side_share: float | None
    condition_id: str
    signal_created_at: RFC3339DateTime
    token_id: str | None
    category: CategoryEdgeHunterRankedSignalOrStr | None
    raw_category: str | None
    title: str | None
    event_slug: str | None
    game_start_time: RFC3339DateTime | None
    piled_side: str | None
    piled_outcome_index: int
    sharp_pct: float | None
    backed_sharp_usd: float
    s_count: int
    a_count: int
    b_count: int
    graded_holders: int
    top_grade: TopGradeEdgeHunterRankedSignalOrStr | None
    smart_score: float | None
    volume: float | None
    net_side: NetSideOrStr | None
    conviction_score: float
    one_way_holder_count: int | None
    hedged_holder_count: int | None
    one_way_graded_usd: float | None
    directional_confidence: float | None
    directional_rank_score: float
    category_skill: EdgeHunterCategorySkillDict
    rank: int
    market_context: EdgeHunterMarketContextDict | None
