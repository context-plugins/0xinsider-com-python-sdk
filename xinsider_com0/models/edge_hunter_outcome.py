from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .edge_hunter_price import EdgeHunterPrice, EdgeHunterPriceDict
from .enums.index import IndexOrInt


class EdgeHunterOutcome(SdkBaseModel):
    """One provider outcome in fixed YES/NO order, including its frozen token identity and independently observed quote.
    Null current_price means no verified current quote is available."""

    index: IndexOrInt
    label: str | None
    provider_id: int | None
    token_id: str | None
    """Frozen provider CLOB token ID for this exact outcome in YES/NO order. Null when unavailable; not a participant
    identity."""

    current_price: EdgeHunterPrice | None


class EdgeHunterOutcomeDict(TypedDict):
    index: IndexOrInt
    label: str | None
    provider_id: int | None
    token_id: str | None
    current_price: EdgeHunterPriceDict | None
