from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .edge_hunter_market_context import EdgeHunterMarketContext, EdgeHunterMarketContextDict
from .enums.admitted_by import AdmittedByOrStr
from .enums.category import CategoryOrStr
from .enums.cohort import CohortOrStr
from .enums.directional_status import DirectionalStatusOrStr
from .enums.piled_outcome_index import PiledOutcomeIndexOrInt
from .enums.provider_read_source import ProviderReadSourceOrStr
from .enums.top_grade import TopGradeOrStr


class EdgeHunterObservation(SdkBaseModel):
    """One explicitly observation-only holder-pile measurement. It is evidence for cohort evaluation, not an execution
    instruction, and is isolated from the funded Edge Hunter signals view."""

    side: str | None
    """The side profitable wallets hold, as a provider-backed display label. Canonical spelling of piled_side (#16310),
    same value: when provider group context is unavailable it may remain a bare Yes/No/Over/Under, so do not use it
    alone as participant identity."""

    backing_score: float
    """Recorded side backing score; higher values indicate stronger backing."""

    side_share: float
    """Signed share of graded money on the side, in [-1, 1]. Canonical spelling of smart_score (#16309, #16310), same
    value."""

    condition_id: str
    """Raw Polymarket condition id."""

    token_id: str
    """Provider-backed Polymarket CLOB token id for the piled outcome. Rows without a verified token terminate before
    emission."""

    category: CategoryOrStr
    """Canonical sport bucket."""

    raw_category: str | None
    """Raw provider category as stored."""

    title: str
    """Provider-backed market title."""

    event_slug: str | None
    event_id: str | None
    """Provider event id when available."""

    parent_event_id: str | None
    """Provider parent-event id used as the first event-cap identity when available."""

    game_start_time: RFC3339DateTime
    """Provider-backed kickoff time in UTC."""

    observed_at: RFC3339DateTime
    """UTC instant when this row finished provider/holder evaluation."""

    cohort: CohortOrStr
    """Source cohort or additive projection view. emerging_pile is projected from wider_holder after source computation,
    overlaps its funnel denominator, and uses the source row's directional evidence."""

    admitted_by: AdmittedByOrStr
    """Which evaluation place in its sport the row took this refresh. most_held: a wider_holder place for up to 8
    markets per sport kicking off within 24 hours, most graded holders first, kept until kickoff while the holder page
    still shows a card or could not be read; also every in_play row, whose places go most graded holders first.
    soonest_kickoff: a wider_holder place among the sport's 8 soonest kickoffs, which is not kept. emerging_pile rows
    carry their source wider_holder row's value. Filter on most_held to keep the most-held selection. most_held_48h:
    every row of an admission=most_held_48h response, which is that opt-in selection (up to 8 markets per sport within
    48 hours, most graded holders first, recomputed every refresh), including a market a default place also evaluates;
    it never appears on a default response."""

    observation_only: Literal[True] = True
    """Always true. This row must not be routed to an order executor."""

    piled_side: str | None
    """Nullable provider-backed piled-outcome display label. When provider group context is unavailable, it may remain a
    bare Yes/No/Over/Under; do not use it alone as participant identity. Deprecated (#16310): ``side`` is the canonical
    spelling and carries the same value; this key stays on the wire."""

    piled_outcome_index: PiledOutcomeIndexOrInt
    """Provider binary-column selector: 0 selects outcome_yes/token_id_yes; 1 selects outcome_no/token_id_no. It does
    not identify home/away or a participant. Use piled_side together with title/event context for display."""

    backed_price: float
    """Aggregate piled-side market midpoint recorded at observed_at. This is an observation price mark, not a wallet
    entry cost."""

    sharp_pct: float
    """Piled-side graded-holder dollar concentration."""

    backed_sharp_usd: float
    """Raw graded-holder USD on the piled outcome."""

    s_count: int
    a_count: int
    b_count: int
    graded_holders: int
    """Piled-side S/A/B holder count."""

    top_grade: TopGradeOrStr
    smart_score: float
    """Canonical signed holder-pile score. Deprecated (#16310): ``side_share`` is the canonical spelling and carries the
    same value; this key stays on the wire."""

    volume: float
    """Cumulative provider taker volume in shares, not cash or dollars."""

    conviction_score: float
    """Recorded conviction score; higher values indicate stronger conviction."""

    provider_read_source: ProviderReadSourceOrStr
    """Whether the provider holder page came from the shared cache or a live provider read."""

    holder_scan_complete: bool
    """True only when the provider page read for each outcome token listed every holder of that token. Observation
    collection reads one 100-row page per token; a token with more holders stays incomplete. False means holder counts
    and dollar totals measure the observed positive-holder subset. sharp_pct describes that observed subset and is not a
    lower bound on the full-population percentage. Incomplete scans cannot satisfy a future capital-promotion gate."""

    holder_snapshot_at: RFC3339DateTime | None
    """Proven provider holder observation time. A warm cache hit uses only the original provider completion time from
    its companion metadata, never cache-read time. A wider_holder or emerging_pile row whose holder read did not finish
    or failed in the current pass may reuse that market's last pregame holder page for up to 15 minutes; an in_play row
    may reuse its last in-play page, read after the provider reported the game live and never before that market's own
    kickoff, for up to 10 minutes. Both ages are counted when the snapshot is computed. Either reuse carries that page's
    original time here and provider_read_source cached. A pregame market more than an hour before kickoff reuses its
    last page the same way until that page is 10 minutes old, and only then is read again. Once that market's own
    kickoff has passed, an in_play row with provider_read_source cached, a warm hit or a reuse, never carries a page
    read before it. Null, malformed, future, or stale holder time fails in-play closed."""

    directional_status: DirectionalStatusOrStr
    """Truthful state of the directional read, which classifies each graded holder by its fresh synced legs across the
    game's markets and, when holder_scan_complete is true, by Polymarket's currentValue on both outcomes of this market.
    A wider_holder row can remain emitted with unavailable and terminal wider_holder_emitted; in_play fails closed
    instead and terminates as in_play_directional_unavailable."""

    one_way_holder_count: int | None
    hedged_holder_count: int | None
    one_way_graded_usd: float | None
    directional_confidence: float | None
    directional_rank_score: float
    """Recorded side ordering score; higher values sort first."""

    rank: int
    """1-based rank within this observation cohort and snapshot."""

    market_context: EdgeHunterMarketContext | None
    """Required nullable frozen metadata context. Null only during the legacy-generation transition; selected reads
    require sidecar readiness and fail closed with 503 instead."""


class EdgeHunterObservationDict(TypedDict):
    side: str | None
    backing_score: float
    side_share: float
    condition_id: str
    token_id: str
    category: CategoryOrStr
    raw_category: str | None
    title: str
    event_slug: str | None
    event_id: str | None
    parent_event_id: str | None
    game_start_time: RFC3339DateTime
    observed_at: RFC3339DateTime
    cohort: CohortOrStr
    admitted_by: AdmittedByOrStr
    observation_only: Literal[True]
    piled_side: str | None
    piled_outcome_index: PiledOutcomeIndexOrInt
    backed_price: float
    sharp_pct: float
    backed_sharp_usd: float
    s_count: int
    a_count: int
    b_count: int
    graded_holders: int
    top_grade: TopGradeOrStr
    smart_score: float
    volume: float
    conviction_score: float
    provider_read_source: ProviderReadSourceOrStr
    holder_scan_complete: bool
    holder_snapshot_at: RFC3339DateTime | None
    directional_status: DirectionalStatusOrStr
    one_way_holder_count: int | None
    hedged_holder_count: int | None
    one_way_graded_usd: float | None
    directional_confidence: float | None
    directional_rank_score: float
    rank: int
    market_context: EdgeHunterMarketContextDict | None
