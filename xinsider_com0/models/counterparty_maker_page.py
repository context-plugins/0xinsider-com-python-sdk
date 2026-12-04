from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .counterparty_participant import CounterpartyParticipant, CounterpartyParticipantDict


class CounterpartyMakerPage(SdkBaseModel):
    analysis_id: str
    snapshot_id: str
    execution_id: str
    items: list[CounterpartyParticipant]
    next_cursor: Optional[str] = UNSET
    """Cursor bound to the analysis, execution, last full-denominator share total, and wallet."""


class CounterpartyMakerPageDict(TypedDict):
    analysis_id: str
    snapshot_id: str
    execution_id: str
    items: list[CounterpartyParticipantDict]
    next_cursor: NotRequired[str]
