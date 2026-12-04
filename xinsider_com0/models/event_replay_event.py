from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .event_replay_freshness import EventReplayFreshness, EventReplayFreshnessDict
from .event_replay_source import EventReplaySource, EventReplaySourceDict
from .large_trade import LargeTrade, LargeTradeDict
from .payload import Payload, PayloadDict


class EventReplayEvent(SdkBaseModel):
    id: str
    """Opaque event identity: the ef_-encoded whale_alerts.id, stable across cursor formats. Deduplicate on this, never
    on cursor or sequence."""

    type_: Literal["whale_trades_inserted"] = Field(default="whale_trades_inserted", alias="type")
    cursor: str
    """Cursor positioned at this event: its (inserted_xid, id) commit-order position. Store the page's next_cursor to
    continue; this one resumes from exactly this event."""

    sequence: int
    """whale_alerts.id of the event. Not monotonic across a replay: events arrive in commit order, so a lower id can
    follow a higher one when its write finished later. Order and resume by cursor, deduplicate by id."""

    published_at: RFC3339DateTime
    payload: Payload
    """What the event announces. Every field is present on every event; a field added later is additive, so a client
    tolerates keys it does not know."""

    trade: OptionalNullable[LargeTrade] = UNSET
    """Present only with expand=trade: the base trade fields for this row, read at request time from one query per page.
    GET /api/v1/large-trades/{id} adds counterparty_analysis; replay does not include it. traded_at, side, size_usd,
    price, outcome, token_id, recorded_signal_score and trader.grade_at_trade with its status are the row's event-time
    facts; trader.grade, trader.username, signal_score, suspicion_score, suspicion_track and market title/slug/category
    are enrichment that can move after the event. null when that route would answer 404 for the row (its trader or
    market is not synced yet)."""

    source: EventReplaySource
    freshness: EventReplayFreshness


class EventReplayEventDict(TypedDict):
    id: str
    type_: Literal["whale_trades_inserted"]
    cursor: str
    sequence: int
    published_at: RFC3339DateTime
    payload: PayloadDict
    trade: NotRequired[LargeTradeDict | None]
    source: EventReplaySourceDict
    freshness: EventReplayFreshnessDict
