from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .counterparty_participant import CounterpartyParticipant, CounterpartyParticipantDict
from .enums.exchange_family import ExchangeFamilyOrStr


class CounterpartyExecution(SdkBaseModel):
    execution_id: str
    exchange_family: ExchangeFamilyOrStr
    """Polymarket exchange contract that emitted the execution: ``ctf_v2`` the CTF Exchange v2, ``neg_risk_ctf_v2`` the
    Neg Risk CTF Exchange v2, ``exchange_v3`` ExchangeV3, which settles Polymarket Protocol V2 binary and neg-risk
    markets. Treat an unknown value as another exchange."""

    transaction_hash: str
    orders_matched_log_index: int
    taker: CounterpartyParticipant
    makers: list[CounterpartyParticipant]
    makers_next_cursor: Optional[str] = UNSET
    """Stable cursor after the last maker included in the bounded inline page."""


class CounterpartyExecutionDict(TypedDict):
    execution_id: str
    exchange_family: ExchangeFamilyOrStr
    transaction_hash: str
    orders_matched_log_index: int
    taker: CounterpartyParticipantDict
    makers: list[CounterpartyParticipantDict]
    makers_next_cursor: NotRequired[str]
