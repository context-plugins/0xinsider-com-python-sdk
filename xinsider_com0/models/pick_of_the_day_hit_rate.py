from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.clv_state import ClvStateOrStr
from .series import Series, SeriesDict


class PickOfTheDayHitRate(SdkBaseModel):
    wins: int
    """Number of decided picks that won."""

    losses: int
    """Number of decided picks that lost."""

    decided: int
    """Number of decided picks (wins + losses); excludes void and pending."""

    pct: float
    """Rolling hit rate as a percentage (wins / decided * 100, to 1 decimal); 0 when none are decided."""

    void: int
    """Number of picks that resolved void (excluded from the hit rate)."""

    pending: int
    """Number of picks still pending resolution (excluded from the hit rate)."""

    stake_usd: float
    """The flat stake every money figure here assumes, in USD: 1000 since 2026-09-22 (100 before). Always present."""

    net_profit_usd: float
    """Cumulative profit (USD) of a stake_usd-per-pick strategy over visible valued settled picks: a priced win pays
    stake_usd/backed_price - stake_usd, every visible loss pays -stake_usd independent of price. A void is not staked
    and adds nothing. An unpriced visible win and a current non-Insider row whose price is gated remain in wins/losses
    but are excluded from price-derived totals."""

    staked_usd: float
    """Total staked (USD) = stake_usd * count of visible valued settled picks: every visible loss and every priced win.
    Voids, unpriced wins and current non-Insider rows whose price is gated are excluded."""

    roi_pct: float
    """Return on the staked amount as a percentage (net_profit_usd / staked_usd * 100, to 1 decimal); 0 when nothing is
    staked."""

    net_profit_display: str
    """Pre-formatted net profit for display, e.g. "+$100" / "-$40". Whole dollars, signed, round-then-signed so a
    rounds-to-zero record reads "+$0" (never "-$0"). Convenience only; net_profit_usd is the source value."""

    roi_display: str
    """Pre-formatted ROI for display, e.g. "+8.3%" / "-20.0%". One decimal, signed, round-then-signed so a
    rounds-to-zero record reads "+0.0%" (never "-0.0%"). Convenience only; roi_pct is the source value."""

    win_rate_display: str
    """Pre-formatted win rate for display, e.g. "92.3%". One decimal, unsigned. Convenience only; pct is the source
    value."""

    unit_score: Optional[float] = UNSET
    """Cumulative net return in stake units over the same valued win/loss population as net_profit_usd."""

    unit_score_display: Optional[str] = UNSET
    """Backend-formatted signed cumulative unit score, for example "+1.25u". Omitted when no valued settled pick
    contributes to the aggregate."""

    clv_pending: int
    """Visible resolved archive rows with no CLV capture disposition yet."""

    clv_unavailable: int
    """Visible resolved archive rows with a terminal non-measured CLV disposition."""

    clv_state: ClvStateOrStr
    """Aggregate CLV state. Counts remain available for mixed measured/pending/unavailable populations."""

    clv_eligible: int
    """Visible resolved archive rows with valid basis-specific CLV entry evidence. Known-source bases require CLOB
    provenance; historical_provider_price_match instead requires source provenance to remain null and the latest
    provider p entry in the one-hour window at or before publication to match the stored display."""

    clv_total: int
    """Every visible resolved archive row, including post-kickoff picks. A price-gated current row is excluded until its
    backed side becomes visible."""

    clv_measured: int
    """Eligible resolved public rows with a measured Polymarket CLOB close."""

    clv_applicable: int
    """Visible resolved rows published before kickoff. This is the CLV coverage denominator."""

    clv_not_applicable: int
    """Visible resolved rows published after kickoff. These rows remain public but do not enter coverage."""

    clv_coverage_pct: Optional[float] = UNSET
    """Measured divided by clv_applicable as a percentage. Omitted when clv_applicable is zero."""

    clv_coverage_display: Optional[str] = UNSET
    """Backend-formatted measured/clv_applicable coverage percentage."""

    clv_coverage_explanation: Optional[str] = UNSET
    """Backend-owned coverage count text, including the excluded post-kickoff count."""

    clv_avg_pct: Optional[float] = UNSET
    """Arithmetic mean of per-pick ratio CLV, (close / entry - 1) * 100. A cheap entry weighs more here than a favorite,
    so the headline average is clv_avg_pp; this field is kept for continuity. Suppressed until at least five measured
    rows exist."""

    clv_avg_display: Optional[str] = UNSET
    """Backend-formatted signed average CLV percentage, present when clv_avg_pct is present."""

    clv_avg_pp: Optional[float] = UNSET
    """Arithmetic mean of the measured closing-line move in percentage points, (close - entry) * 100, so every pick
    counts on the same scale. The headline CLV average. Covers the same measured rows as clv_avg_pct and is suppressed
    under the same five-row floor."""

    clv_avg_pp_display: Optional[str] = UNSET
    """Backend-formatted signed average in percentage points, for example "+0.4 pp"; a value that rounds to zero reads
    "0.0 pp". Present when clv_avg_pp is present."""

    clv_beats_close: int
    """Measured public rows where close is strictly greater than entry."""

    clv_ties: int
    """Measured public rows where close exactly equals entry."""

    series: list[Series]
    """Cumulative track-record series, one point per decided (win/loss) pick in ascending pick_date order (pending and
    void picks add no point). A non-valued decided row carries cumulative profit forward while advancing hit rate. The
    last point's net_profit_usd and hit_rate_pct equal the headline net_profit_usd and pct by construction. Empty when
    nothing is decided."""


class PickOfTheDayHitRateDict(TypedDict):
    wins: int
    losses: int
    decided: int
    pct: float
    void: int
    pending: int
    stake_usd: float
    net_profit_usd: float
    staked_usd: float
    roi_pct: float
    net_profit_display: str
    roi_display: str
    win_rate_display: str
    unit_score: NotRequired[float]
    unit_score_display: NotRequired[str]
    clv_pending: int
    clv_unavailable: int
    clv_state: ClvStateOrStr
    clv_eligible: int
    clv_total: int
    clv_measured: int
    clv_applicable: int
    clv_not_applicable: int
    clv_coverage_pct: NotRequired[float]
    clv_coverage_display: NotRequired[str]
    clv_coverage_explanation: NotRequired[str]
    clv_avg_pct: NotRequired[float]
    clv_avg_display: NotRequired[str]
    clv_avg_pp: NotRequired[float]
    clv_avg_pp_display: NotRequired[str]
    clv_beats_close: int
    clv_ties: int
    series: list[SeriesDict]
