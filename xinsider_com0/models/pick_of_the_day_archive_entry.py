from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Date, Optional, RFC3339DateTime, SdkBaseModel
from .enums.clv_applicability import ClvApplicabilityOrStr
from .enums.outcome0_xinsider_com_pick_of_the_day_api import Outcome0XinsiderComPickOfTheDayApiOrStr
from .enums.required_tier import RequiredTierOrStr


class PickOfTheDayArchiveEntry(SdkBaseModel):
    pick_date: Date
    """The pick's local publication date (YYYY-MM-DD)."""

    pick_rank: int
    """Deprecated compatibility daily release slot; use pick_id for identity and publication_order for scheduling."""

    published_at: Optional[RFC3339DateTime] = UNSET
    """When this selection was published, as RFC3339 UTC. Use this instant for publication feeds and timelines;
    pick_date is the America/New_York product day, not a publication timestamp. Absent only for historical rows whose
    publication instant is unknown."""

    matchup: Optional[str] = UNSET
    """Human-readable matchup (e.g. "Portugal vs. Uzbekistan")."""

    category: Optional[str] = UNSET
    """Frozen canonical sport bucket (e.g. "Basketball", "MMA", or "Soccer"). Existing semantics are unchanged;
    presentation consumers should prefer display_category when present."""

    display_category: Optional[str] = UNSET
    """Frozen public presentation category. Tennis uses the provider-verified ATP or WTA tour, including Wimbledon and
    doubles; unknown tours retain Tennis. Every men's and women's cricket competition uses Cricket. Other sports use the
    curated league, esports title or soccer competition label, then the provider series name without its season year,
    then category when no competition is known. The canonical category and measured cohort are unchanged: an esports
    title still uses the pooled Esports category. Optional for mixed-version client compatibility."""

    image_url: Optional[str] = UNSET
    """Provider (Polymarket Gamma) market thumbnail URL (markets.image); omitted (not null) when the market has no
    image. Public regardless of the backed-side gate, so present for pending rows too."""

    pick_outcome_label: Optional[str] = UNSET
    """The backed side's outcome label. Omitted for a still-pending pick when the request is not from an authenticated
    Pro key."""

    top_grade: Optional[str] = UNSET
    """Recorded top grade on the backed side in the public V1 compatibility projection. Omitted when unavailable.
    Historical values remain recorded snapshots."""

    outcome: Outcome0XinsiderComPickOfTheDayApiOrStr
    """Settlement outcome of the backed side; 'pending' until the market resolves."""

    outcome_display: Optional[str] = UNSET
    """Pre-formatted settlement status for display: "Win" / "Loss" / "Void" / "Pending" -- the outcome enum above as a
    label, from the same formatter the pick payload's outcome_display uses. Convenience only; outcome is the source
    value."""

    resolved_at: Optional[RFC3339DateTime] = UNSET
    """When outcome was LAST written to a settled value (RFC3339 UTC), the same instant the commitment ledger publishes.
    It moves with a corrected market re-mapping an already-settled pick. Omitted (not null) for a pending pick and for a
    pick that settled before the instant was recorded, so absence means the instant is unknown, never that the pick is
    unsettled -- outcome answers that. Additive and optional for mixed-version client compatibility."""

    stake_usd: Optional[float] = UNSET
    """The flat stake this row was valued at, in USD: 1000 since 2026-09-22 (100 before). Every row of the record is
    valued at the current stake, including picks published before the change. Present exactly when return_usd is."""

    return_usd: Optional[float] = UNSET
    """Gross return of stake_usd on this resolved pick: a win returns stake_usd / backed_price and a loss returns 0. A
    loss always returns 0 (the whole stake is lost regardless of price). The operand is published beside it as
    backed_price on every row that carries a return, so the entry never has to be recovered by inverting this number.
    Omitted (not null) for a still-pending pick, for a void (the market settled with no winner, or the game was
    suspended or postponed and not completed within 72 hours of kickoff, so the pick is not staked) and for a resolved
    WIN with no frozen price (a win's payout needs the price); mirrors the backend skip-when-absent behavior and the
    route-client optional (non-nullable) schema."""

    return_per_100: Optional[float] = UNSET
    """The same return on a literal $100 (a win returns 100 / backed_price, a loss 0), kept for compatibility: the field
    predates stake_usd and its name promises the $100 basis. Present exactly when return_usd is."""

    payout_display: Optional[str] = UNSET
    """Pre-formatted return_usd as USD with cents: "$2,000.00". Present exactly when return_usd is -- it is formatted
    from that already-gated value -- so it is omitted for a still-pending pick, a void, an unpriced win, and any pick
    whose backed side is withheld. Convenience only; return_usd is the source value."""

    backed_price: Optional[float] = UNSET
    """Frozen price of the backed side (0..1) that return_usd and return_per_100 were computed from: on a win, stake_usd
    / backed_price equals return_usd. It is the Polymarket CLOB order book midpoint at release, frozen write-once at
    publication, not an executed fill: a buyer lifts the ask, so a subscriber's own entry is usually a little worse than
    this price. Present exactly when return_usd is, and on a void, which carries no return: so it is omitted for a
    still-pending pick, an unpriced win, and any pick whose backed side is withheld."""

    clv_pct: Optional[float] = UNSET
    """Closing-line value toward the backed side, computed as (close / entry - 1) * 100. Omitted when the row is gated,
    ineligible, or not measured."""

    clv_display: Optional[str] = UNSET
    """Backend-formatted signed CLV percentage, present exactly when clv_pct is present."""

    clv_entry_price: Optional[float] = UNSET
    """Entry operand of clv_pct: the frozen pick probability the close is compared against. It equals backed_price,
    which CLV eligibility requires. Present exactly when clv_pct is."""

    clv_close_price: Optional[float] = UNSET
    """Close operand of clv_pct: the last valid Polymarket probability before the close bound (kickoff, or the first
    instant the live feed reported the game in progress when that came earlier). Present exactly when clv_pct is; the
    close timestamp stays private."""

    clv_applicability: Optional[ClvApplicabilityOrStr] = UNSET
    """Whether CLV applies. A visible resolved pick published after kickoff is not_applicable."""

    clv_explanation: Optional[str] = UNSET
    """Backend-owned CLV text. A measured row names the entry, then the close, then the formula (close / entry - 1) x
    100 and its rounded result; otherwise it gives the reason CLV does not apply or is unavailable."""

    clv_status: Optional[str] = UNSET
    """Exact backend CLV capture disposition for this visible row. Pending and terminal provider or quality statuses are
    distinguishable; capture timestamps are never serialized, while a measured row's entry and close prices are
    published as clv_entry_price and clv_close_price."""

    clv_basis: Optional[str] = UNSET
    """Backend-owned CLV evidence basis. Source-null price-match bases preserve unknown original provenance.
    ``historical_provider_nearby_price_match`` requires a matching Polymarket point within five minutes before
    publication."""

    unit_score: Optional[float] = UNSET
    """Net return for this pick in stake units (return_usd / stake_usd - 1), where one unit is one stake_usd stake; the
    same figure under any stake size. Omitted when the backed side is withheld or the pick is not valued."""

    unit_score_display: Optional[str] = UNSET
    """Backend-formatted signed unit score, present exactly when unit_score is present."""

    required_tier: Optional[RequiredTierOrStr] = UNSET
    """The account or paid tier needed to open this unresolved rank."""

    backed_side_locked: Optional[bool] = UNSET
    """True for an unauthorized unresolved row. Game identity, category, image, publication clock and all backed facts
    are omitted."""

    pick_id: str
    """Stable pick row identity as decimal text. Never use a quality rank as identity."""

    publication_order: int
    """Compatibility release slot. No quality claim; historic scheduling order is retained."""

    is_free_selection: bool
    """Viewer-independent free selection designation. New rows store it explicitly; historic null storage uses the
    original free slot."""

    supersedes_pick_id: str | None
    """Deprecated (#24157): always null. No replacement lineage was ever recorded in this field; the key stays so
    existing V1 clients keep parsing. Identify a pick by pick_id."""


class PickOfTheDayArchiveEntryDict(TypedDict):
    pick_date: Date
    pick_rank: int
    published_at: NotRequired[RFC3339DateTime]
    matchup: NotRequired[str]
    category: NotRequired[str]
    display_category: NotRequired[str]
    image_url: NotRequired[str]
    pick_outcome_label: NotRequired[str]
    top_grade: NotRequired[str]
    outcome: Outcome0XinsiderComPickOfTheDayApiOrStr
    outcome_display: NotRequired[str]
    resolved_at: NotRequired[RFC3339DateTime]
    stake_usd: NotRequired[float]
    return_usd: NotRequired[float]
    return_per_100: NotRequired[float]
    payout_display: NotRequired[str]
    backed_price: NotRequired[float]
    clv_pct: NotRequired[float]
    clv_display: NotRequired[str]
    clv_entry_price: NotRequired[float]
    clv_close_price: NotRequired[float]
    clv_applicability: NotRequired[ClvApplicabilityOrStr]
    clv_explanation: NotRequired[str]
    clv_status: NotRequired[str]
    clv_basis: NotRequired[str]
    unit_score: NotRequired[float]
    unit_score_display: NotRequired[str]
    required_tier: NotRequired[RequiredTierOrStr]
    backed_side_locked: NotRequired[bool]
    pick_id: str
    publication_order: int
    is_free_selection: bool
    supersedes_pick_id: str | None
