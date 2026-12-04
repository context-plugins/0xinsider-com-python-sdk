from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .counterparty_match_breakdown import CounterpartyMatchBreakdown, CounterpartyMatchBreakdownDict
from .enums.identity_status import IdentityStatusOrStr


class CounterpartyParticipant(SdkBaseModel):
    counterparty_key: str
    execution_wallet: str
    """Lowercase Polygon wallet from the exact OrderFilled log."""

    identity_status: IdentityStatusOrStr
    resolved_user_id: Optional[str] = UNSET
    wallet_family: Optional[str] = UNSET
    resolution_block: Optional[int] = UNSET
    resolution_source: Optional[str] = UNSET
    display_name: Optional[str] = UNSET
    grade: Optional[str] = UNSET
    last_traded_at: Optional[RFC3339DateTime] = UNSET
    """Latest nonfuture recorded wallet-wide trade time for the tracked trader supplying this participant's grade.
    Omitted when unavailable; not the receipt time or the owner EOA's activity. Trader context is read with the response
    and is not frozen by execution membership snapshots."""

    profile_segment: Optional[str] = UNSET
    """0xinsider profile path segment for this participant, present only when the execution wallet has a tracked trader:
    ``@<username>`` when that username resolves to the trader alone, otherwise the trader's lowercase wallet.
    Percent-encode the part after ``@`` and append to ``https://0xinsider.com/profile/``."""

    maker_fill_count: int
    filled_shares: str
    """Exact decimal shares."""

    filled_usdc: str
    """Exact decimal USDC amount."""

    share_pct: str
    """Participant share of the exact execution, from 0 through 100."""

    match_breakdown: list[CounterpartyMatchBreakdown]


class CounterpartyParticipantDict(TypedDict):
    counterparty_key: str
    execution_wallet: str
    identity_status: IdentityStatusOrStr
    resolved_user_id: NotRequired[str]
    wallet_family: NotRequired[str]
    resolution_block: NotRequired[int]
    resolution_source: NotRequired[str]
    display_name: NotRequired[str]
    grade: NotRequired[str]
    last_traded_at: NotRequired[RFC3339DateTime]
    profile_segment: NotRequired[str]
    maker_fill_count: int
    filled_shares: str
    filled_usdc: str
    share_pct: str
    match_breakdown: list[CounterpartyMatchBreakdownDict]
