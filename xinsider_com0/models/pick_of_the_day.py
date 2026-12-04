from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.outcome0_xinsider_com_pick_of_the_day_api import Outcome0XinsiderComPickOfTheDayApiOrStr
from .enums.platform0_xinsider_com_pick_of_the_day_api import Platform0XinsiderComPickOfTheDayApiOrStr
from .locked_pick import LockedPick, LockedPickDict
from .pick_holder import PickHolder, PickHolderDict
from .pick_lead_backer_pick_of_the_day import PickLeadBackerPickOfTheDay, PickLeadBackerPickOfTheDayDict
from .pick_sports_context import PickSportsContext, PickSportsContextDict
from .potd_entry_authorization_pick_of_the_day import (
    PotdEntryAuthorizationPickOfTheDay,
    PotdEntryAuthorizationPickOfTheDayDict,
)
from .proof_pending_pick_slot import ProofPendingPickSlot, ProofPendingPickSlotDict
from .qualifying_expert import QualifyingExpert, QualifyingExpertDict
from .scheduled_pick_slot import ScheduledPickSlot, ScheduledPickSlotDict


class PickOfTheDay(SdkBaseModel):
    state: Literal["full"] = "full"
    """Full success containing entitled proof-readable picks."""

    pick_date: Optional[Date] = UNSET
    """The pick's local publication date (YYYY-MM-DD)."""

    pick_rank: Optional[int] = UNSET
    """Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling."""

    picks: Optional[list[PickOfTheDay]] = UNSET
    """Published picks for this product day in the returned display order. Use pick_id for identity."""

    pick_count: Optional[int] = UNSET
    """Number of items in ``picks``: the proof-readable picks. Picks held in ``proof_pending_picks`` are not counted."""

    scheduled_picks: Optional[list[ScheduledPickSlot]] = UNSET
    """Rank-ordered entitled selections that have not released. Every row retains release_at and kickoff; unauthorized
    scheduled ranks appear only in identity-free locked_picks."""

    matchup: Optional[str] = UNSET
    """Human-readable matchup (e.g. "Portugal vs. Uzbekistan")."""

    category: Optional[str] = UNSET
    """Recorded canonical sport category. Prefer display_category for the public competition label."""

    display_category: Optional[str] = UNSET
    """Frozen public presentation category. Tennis uses the provider-verified ATP or WTA tour, including Wimbledon and
    doubles; unknown tours retain Tennis. Every men's and women's cricket competition uses Cricket. Other sports use the
    curated league, esports title or soccer competition label, then the provider series name without its season year,
    then category when no competition is known. The canonical category and measured cohort are unchanged: an esports
    title still uses the pooled Esports category. Optional for mixed-version client compatibility."""

    platform: Optional[Platform0XinsiderComPickOfTheDayApiOrStr] = UNSET
    """Provider platform. Always polymarket."""

    release_at: Optional[RFC3339DateTime] = UNSET
    """The pick's stored release instant. Use the returned timestamp; published_at records when publication occurred."""

    is_locked: Optional[bool] = UNSET
    """True only before the pick's stored release instant (a pre-release embargo flag); effectively always false on a
    served, already-published pick. To detect that the backed game has kicked off, use ``game_started``."""

    game_started: Optional[bool] = UNSET
    """True once the backed game's kickoff has passed (kickoff <= now). When true the snapshotted pre-game price is no
    longer actionable. Absent for a legacy pick with no stored kickoff (treat as not-started)."""

    game_ended: Optional[bool] = UNSET
    """Whether the backed game is over according to the cached live scoreboard, read at serve time. Tells a finished
    game from one still in play before ``outcome`` settles. Omitted when the pick has no event slug or no scoreboard is
    cached for it; absence is unknown, never false."""

    outcome: Optional[Outcome0XinsiderComPickOfTheDayApiOrStr] = UNSET
    """Settlement outcome of the backed side; 'pending' until the market resolves."""

    outcome_display: Optional[str] = UNSET
    """Pre-formatted SETTLEMENT STATUS for display: "Win" / "Loss" / "Void" / "Pending" -- the outcome enum above as a
    label. Convenience only; outcome is the source value. NOTE: this is the win/loss STATUS, not the backed side. The
    backed side is pick_outcome_label ("Belgium (-2.5)") -- a different field answering a different question."""

    pick_outcome_label: Optional[str] = UNSET
    """The backed side phrased as a bet: a team for a moneyline (e.g. "Portugal"), the handicap line for a spread (e.g.
    "Belgium (-2.5)"), or "{team} to advance" for a knockout advancement market (e.g. "Spain to advance")."""

    token_id: Optional[str] = UNSET
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the backed outcome; omitted when unavailable
    (e.g. unsynced markets)."""

    position: Optional[str] = UNSET
    """The backed side phrased as a bet (e.g. "Portugal to win")."""

    side_summary: Optional[str] = UNSET
    """One-line summary of which side sharp money is backing. Required on every item in ``picks``: a current-day
    published pick whose required holder proof is not safely readable is listed in ``proof_pending_picks`` instead of
    being served with a partial success shape or a synthetic zero, and the route returns 503 read_model_warming only
    when no published pick has readable proof."""

    sharp_wallet_count: Optional[int] = UNSET
    """S/A wallet count on the backed side in the public V1 compatibility projection."""

    smart_wallet_count: Optional[int] = UNSET
    """Deprecated spelling of sharp_wallet_count with the same value."""

    top_grade: Optional[str] = UNSET
    """Best recorded S/A grade in the public V1 compatibility projection."""

    sharp_usd: Optional[float] = UNSET
    """Recorded sharp-money magnitude in USD when available."""

    smart_usd: Optional[float] = UNSET
    """Deprecated spelling of sharp_usd with the same value."""

    backed_price: Optional[float] = UNSET
    """Frozen pre-game probability (0..1) for the backed side, written once at publication. It is the Polymarket CLOB
    order book midpoint at release, not an executed fill: a buyer lifts the ask, so a subscriber's own entry is usually
    a little worse than this price."""

    entry_price_note: Optional[str] = UNSET
    """Full-only disclosure when backed_price was recovered from provider history within 30 seconds before publication.
    Render beside the price. Absent for ordinary publication captures and teasers; this is a historical reference, not
    an executed fill."""

    odds_display: Optional[str] = UNSET
    """Pre-formatted backed_price as cents-on-the-dollar odds, to ONE decimal: "62.0c" / "99.9c". Never rounded to a
    whole cent -- a 99.9c favorite is not a 100c certainty. Convenience only; backed_price is the source value. Omitted
    when backed_price is."""

    stake_usd: Optional[float] = UNSET
    """The flat stake the published record puts on every pick, in USD: 1000 since 2026-09-22 (it was 100 before).
    Present exactly when return_usd is, so a reader never has to know the stake from anywhere else."""

    return_usd: Optional[float] = UNSET
    """Gross return of stake_usd at the frozen midpoint price (stake_usd / backed_price). A real fill pays the ask, so
    an executed stake usually returns a little less. Omitted with backed_price."""

    return_per_100: Optional[float] = UNSET
    """The same return on a literal $100 (100 / backed_price), kept for compatibility: the field predates stake_usd and
    its name promises the $100 basis, so a client that scales it to its own stake stays right. Present exactly when
    return_usd is."""

    payout_display: Optional[str] = UNSET
    """Pre-formatted return_usd as USD with cents and thousands separators: "$1,612.90" / "$12,500.00". The GROSS return
    (the stake included), so it carries no sign. Convenience only; return_usd is the source value. Omitted when
    return_usd is."""

    profit_display: Optional[str] = UNSET
    """Pre-formatted PROFIT on the stake -- return_usd minus stake_usd, i.e. the payout net of what you put in -- as a
    signed USD string: "+$612.90". Distinct from payout_display, which is gross. Omitted when return_usd is."""

    clv_status: Optional[str] = UNSET
    """Backend-owned CLV capture disposition. "pending" means no capture decision exists yet; terminal provider or
    quality statuses remain distinguishable. The raw close price and timestamp are never serialized."""

    clv_basis: Optional[str] = UNSET
    """Backend-owned CLV evidence basis. ``frozen_displayed_entry`` uses the persisted displayed entry.
    ``historical_provider_entry`` uses a known-CLOB point at or before publication. ``historical_provider_price_match``
    requires the latest point in the prior hour to match. ``historical_provider_nearby_price_match`` requires a matching
    point within five minutes before publication. Source-null bases preserve unknown original provenance."""

    clv_pct: Optional[float] = UNSET
    """Closing-line value toward the backed side, computed as (close / entry - 1) * 100. The basis-specific provider p
    entry must match the stored display; historical_provider_price_match also requires source provenance to remain null
    and its latest entry to be within the one-hour window at or before publication. Every basis requires a later
    quality-checked p close from the same series in the bounded post-entry, pre-kickoff window. Omitted when not
    measured."""

    clv_display: Optional[str] = UNSET
    """Backend-formatted signed CLV percentage, present exactly when clv_pct is present."""

    clv_explanation: Optional[str] = UNSET
    """Backend-owned CLV formula text with the entry probability, close probability, and rounded result. Provider
    timestamps remain private."""

    unit_score: Optional[float] = UNSET
    """Net return for the pick in stake units (return_usd / stake_usd - 1); one unit is one stake_usd stake, and the
    figure is the same under any stake size. Omitted when the outcome is not valued."""

    unit_score_display: Optional[str] = UNSET
    """Backend-formatted signed unit score, present exactly when unit_score is present."""

    sharp_pct: Optional[float] = UNSET
    """Recorded sharp-money share as a 0..1 fraction when available. This is not a winning probability."""

    market_pct: Optional[float] = UNSET
    """Recorded market-implied probability as a 0..1 fraction when available."""

    qualifying_expert: Optional[QualifyingExpert] = UNSET
    """Optional recorded specialist facts on a full response. These describe the trader, not the pick's win probability.
    Omitted when no recorded specialist is available."""

    traders: Optional[int] = UNSET
    """Public V1 S/A wallet count on the backed side, equal to sharp_wallet_count."""

    backed_sharp_usd: Optional[float] = UNSET
    """Recorded aggregate backed-side position value in USD when available, not a live balance or entry cost. The
    display_holders roster can include additional wallets; use the returned aggregate rather than summing that
    roster."""

    holders: Optional[list[PickHolder]] = UNSET
    """Bounded S/A holder display projection from the recorded snapshot. Historical rows retain their recorded display
    shape."""

    display_holders: Optional[list[PickHolder]] = UNSET
    """Optional recorded holder roster in display order, with lead_backer first when present. Preserve the returned
    order. The roster can include wallets outside the recorded count and aggregate fields; do not derive holder_count,
    wallet counts or backed_sharp_usd from its length or a sum. Position values are gross holdings on the backed outcome
    and can coexist with holdings on the other outcome. Historical rows retain their recorded display shape."""

    holder_count: Optional[int] = UNSET
    """S/A holder count for the public V1 compatibility projection. display_holders can include additional grades."""

    thesis: Optional[str] = UNSET
    """Display-ready explanation of the recorded pick. Render the returned text rather than reconstructing it from
    holder counts or grades."""

    market_url: Optional[str] = UNSET
    """Canonical web market URL."""

    polymarket_url: Optional[str] = UNSET
    """Where this pick's outbound Polymarket link lands: Polymarket's own redirect answer for ``/event/<event_slug>``,
    carrying the referral tag. Omitted until that redirect has been resolved; link to the event page instead when it is
    absent."""

    event_slug: Optional[str] = UNSET
    """The canonical /event game-page slug (one neutral page per game); omitted when the game has no neutral event
    page."""

    event_link_slug: OptionalNullable[str] = UNSET
    """Backend-resolved /event destination slug for the source market. Omitted outside full responses; null is an
    authoritative no-link decision."""

    sports_context: Optional[PickSportsContext] = UNSET
    """Provider-first sports context for the pick's market (team logos, league branding, live score). Full-state only;
    omitted when the pick is not a team-sports market."""

    disclaimer: Optional[str] = UNSET
    """Risk disclaimer shown with every pick."""

    proof_pending_picks: Optional[list[ProofPendingPickSlot]] = UNSET
    """Entitled published picks whose holder proof is unreadable, ordered by rank. Unauthorized ranks appear only in
    locked_picks and cannot trigger proof warming. Read retry_at for the next read."""

    entry_authorization: Optional[PotdEntryAuthorizationPickOfTheDay] = UNSET
    """Optional full-response entry authorization. Missing or expired authorization cannot authorize an automated
    entry."""

    locked_picks: Optional[list[LockedPick]] = UNSET
    """Unauthorized unresolved published or scheduled ranks. Contains no game, provider identity, price, or identifying
    clock. Pro may upgrade to Max to open these ranks."""

    message: Optional[str] = UNSET
    """Actionable status, including Upgrade to Max when only locked ranks are published."""

    pick_id: Optional[str] = UNSET
    """Stable pick row identity as decimal text. Never use a quality rank as identity."""

    publication_order: Optional[int] = UNSET
    """Compatibility release slot. No quality claim; historic scheduling order is retained."""

    is_free_selection: Optional[bool] = UNSET
    """Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    original free slot."""

    supersedes_pick_id: str | None
    """Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    existing V1 clients keep parsing. Identify a pick by pick_id."""

    lead_backer: Optional[PickLeadBackerPickOfTheDay] = UNSET
    """Optional full-only lead wallet publication facts. Omitted on legacy picks or when the recorded evidence is
    unavailable."""


class PickOfTheDayDict(TypedDict):
    state: Literal["full"]
    pick_date: NotRequired[Date]
    pick_rank: NotRequired[int]
    picks: NotRequired[list[PickOfTheDayDict]]
    pick_count: NotRequired[int]
    scheduled_picks: NotRequired[list[ScheduledPickSlotDict]]
    matchup: NotRequired[str]
    category: NotRequired[str]
    display_category: NotRequired[str]
    platform: NotRequired[Platform0XinsiderComPickOfTheDayApiOrStr]
    release_at: NotRequired[RFC3339DateTime]
    is_locked: NotRequired[bool]
    game_started: NotRequired[bool]
    game_ended: NotRequired[bool]
    outcome: NotRequired[Outcome0XinsiderComPickOfTheDayApiOrStr]
    outcome_display: NotRequired[str]
    pick_outcome_label: NotRequired[str]
    token_id: NotRequired[str]
    position: NotRequired[str]
    side_summary: NotRequired[str]
    sharp_wallet_count: NotRequired[int]
    smart_wallet_count: NotRequired[int]
    top_grade: NotRequired[str]
    sharp_usd: NotRequired[float]
    smart_usd: NotRequired[float]
    backed_price: NotRequired[float]
    entry_price_note: NotRequired[str]
    odds_display: NotRequired[str]
    stake_usd: NotRequired[float]
    return_usd: NotRequired[float]
    return_per_100: NotRequired[float]
    payout_display: NotRequired[str]
    profit_display: NotRequired[str]
    clv_status: NotRequired[str]
    clv_basis: NotRequired[str]
    clv_pct: NotRequired[float]
    clv_display: NotRequired[str]
    clv_explanation: NotRequired[str]
    unit_score: NotRequired[float]
    unit_score_display: NotRequired[str]
    sharp_pct: NotRequired[float]
    market_pct: NotRequired[float]
    qualifying_expert: NotRequired[QualifyingExpertDict]
    traders: NotRequired[int]
    backed_sharp_usd: NotRequired[float]
    holders: NotRequired[list[PickHolderDict]]
    display_holders: NotRequired[list[PickHolderDict]]
    holder_count: NotRequired[int]
    thesis: NotRequired[str]
    market_url: NotRequired[str]
    polymarket_url: NotRequired[str]
    event_slug: NotRequired[str]
    event_link_slug: NotRequired[str | None]
    sports_context: NotRequired[PickSportsContextDict]
    disclaimer: NotRequired[str]
    proof_pending_picks: NotRequired[list[ProofPendingPickSlotDict]]
    entry_authorization: NotRequired[PotdEntryAuthorizationPickOfTheDayDict]
    locked_picks: NotRequired[list[LockedPickDict]]
    message: NotRequired[str]
    pick_id: NotRequired[str]
    publication_order: NotRequired[int]
    is_free_selection: NotRequired[bool]
    supersedes_pick_id: str | None
    lead_backer: NotRequired[PickLeadBackerPickOfTheDayDict]
