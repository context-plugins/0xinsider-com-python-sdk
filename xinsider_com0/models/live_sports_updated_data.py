from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.changed import ChangedOrStr
from .live_sports_score_entry import LiveSportsScoreEntry, LiveSportsScoreEntryDict


class LiveSportsUpdatedData(SdkBaseModel):
    """``live_sports_updated`` data: one bounded pulse for one live game. A pulse fires when a material field moved
    since this game's previous delivered pulse (``scores``, ``status``, ``period``, ``live``, ``ended``), at most once
    per game per 20 seconds. A ``live`` or ``ended`` transition is exempt from that interval, and the game clock alone
    never fires a pulse. Suppressed frames are folded into the next pulse's ``changed``, and its body carries the
    current state."""

    event_slug: str
    """The Polymarket event slug this game trades under."""

    game_id: str | None
    """Provider game id, or ``null`` when the frame carried none."""

    league: str | None
    """League abbreviation, or ``null``."""

    version: int
    """Durable per-game pulse ordinal, increasing by one per delivered pulse. Deliveries are not ordered, so drop a
    pulse whose version you already saw."""

    changed: list[ChangedOrStr]
    """Material fields that moved since this game's previous delivered pulse."""

    observed_at: RFC3339DateTime | None
    """Provider frame time, or ``null`` when the frame carried none. Never replaced with a local clock."""

    published_at: RFC3339DateTime
    """When the pulse was admitted."""

    status: str | None
    """Provider status text, or ``null``."""

    period: str | None
    """Provider period text ("Q3", "Map 2/3"), or ``null``."""

    clock: str | None
    """Game clock, or ``null``. Not a material field: it never fires a pulse on its own."""

    live: bool | None
    """Provider live flag, or ``null`` when the frame carried none."""

    ended: bool
    """Whether the provider has marked this game final."""

    scores: list[LiveSportsScoreEntry]
    """Per-side scores, one line per team."""

    series_format: str | None
    """Esports ``BoN`` series token, or ``null`` on every other sport."""

    snapshot_url: str
    """Public game page. Re-read it after a gap instead of replaying pulses."""


class LiveSportsUpdatedDataDict(TypedDict):
    event_slug: str
    game_id: str | None
    league: str | None
    version: int
    changed: list[ChangedOrStr]
    observed_at: RFC3339DateTime | None
    published_at: RFC3339DateTime
    status: str | None
    period: str | None
    clock: str | None
    live: bool | None
    ended: bool
    scores: list[LiveSportsScoreEntryDict]
    series_format: str | None
    snapshot_url: str
