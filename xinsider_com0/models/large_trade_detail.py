from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .counterparty_analysis import CounterpartyAnalysis, CounterpartyAnalysisDict
from .enums.side import SideOrStr
from .enums.suspicion_track import SuspicionTrackOrStr
from .market import Market, MarketDict
from .trader import Trader, TraderDict


class LargeTradeDetail(SdkBaseModel):
    id: str
    """Prefixed ID (wt_...)."""

    traded_at: RFC3339DateTime
    size_usd: float
    side: SideOrStr
    outcome: str | None
    """Traded outcome label (e.g. "Yes"/"No"/team name), resolved provider-first from the trade's outcome_index against
    market_canonical (index 0 -> yes, 1 -> no). Distinct axis from side (BUY/SELL): side is the trade direction, outcome
    is which leg was traded. null for multi-outcome (outcome_index >= 2) or unsynced markets, and for a Polymarket trade
    recorded before 2026-04-02T00:00:00Z unless its stored outcome_index was verified against the fill's own trade
    records (before that date the stored index was wrong for a large share of trades; an unverified side is unknown, not
    defaulted)."""

    token_id: str | None
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the traded outcome; null when unavailable
    (e.g. unsynced markets) and for a Polymarket trade recorded before 2026-04-02T00:00:00Z whose traded side is not
    verified (the same rule as outcome)."""

    price: float
    review_score: float
    """Current trade review score on a 0..1 scale; higher values indicate a stronger review signal. This is the current
    response value and can differ from the recorded score. Missing measurements remain unavailable."""

    signal_score: float
    """Deprecated alias of review_score with the same current value and 0..1 scale. Sunset 2027-02-01 (#29352): removed
    from V1 on that date; read review_score."""

    recorded_review_score: float | None
    """0.0–1.0 review score written once when the trade row is inserted, from the trader's statistics at that moment.
    Populated from 2026-08-03T11:59Z; older rows return null and are never backfilled, because a backfill could only
    read today's statistics. If a trade is added later, its time-sensitive recorded score reflects that delay. Canonical
    since #16311; recorded_signal_score carries the same value."""

    recorded_signal_score: float | None
    """0.0–1.0 review score written once when the trade row is inserted; null before 2026-08-03T11:59Z. Deprecated
    (#16311): ``recorded_review_score`` is the canonical spelling and carries the same value; this key stays on the wire
    until its sunset on 2027-02-01 (#29352), when it is removed."""

    suspicion_score: int | None
    """Persisted live suspicion score from the scorer. Null when the row has no persisted score."""

    suspicion_track: SuspicionTrackOrStr | None
    """Persisted scorer track. Null when a legacy row has no stored track label."""

    market_volume_share: Optional[float] = UNSET
    """This fill's size relative to its market: its share count (size_usd / price) divided by the shares the market has
    traded, Polymarket's recorded volume, which counts shares rather than dollars, as observed at or after the trade, so
    the value always falls between 0 and 1 inclusive. A 20,000-share fill is 0.00005 of a market that has traded 400M
    shares and 0.125 of one that has traded 160,000, which size_usd alone cannot distinguish. Absent when no volume
    figure recorded at or after the trade is available, or when that figure is smaller than the fill; never 0 as a
    stand-in and never capped at 1, because a denominator we cannot trust publishes nothing rather than a trimmed
    number. A market's volume keeps growing, so the same trade reports a smaller share as the market trades on."""

    trader: Trader
    market: Market
    counterparty_analysis: CounterpartyAnalysis


class LargeTradeDetailDict(TypedDict):
    id: str
    traded_at: RFC3339DateTime
    size_usd: float
    side: SideOrStr
    outcome: str | None
    token_id: str | None
    price: float
    review_score: float
    signal_score: float
    recorded_review_score: float | None
    recorded_signal_score: float | None
    suspicion_score: int | None
    suspicion_track: SuspicionTrackOrStr | None
    market_volume_share: NotRequired[float]
    trader: TraderDict
    market: MarketDict
    counterparty_analysis: CounterpartyAnalysisDict
