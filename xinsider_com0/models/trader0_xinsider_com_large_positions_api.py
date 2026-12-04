from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.grade import GradeOrStr


class Trader0XinsiderComLargePositionsApi(SdkBaseModel):
    id: str
    """Prefixed ID (``trd_...``)."""

    address: str
    username: Optional[str] = UNSET
    grade: Optional[GradeOrStr] = UNSET
    win_rate: Optional[float] = UNSET
    """Sports and esports win rate as a ratio from 0 to 1 (0.62 means 62%): wins over the decided sports and esports
    markets on the wallet's record, the same figure as pnl.in_scope.win_rate on GET /api/v1/trader/{address}. Since
    2026-10-27 it no longer counts other markets (#29953). Absent when the wallet has no record or no decided market."""

    pnl: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was Polymarket's net total P&L over every Polymarket market of the
    wallet, and wallet figures cover sports and esports markets only (#29953). Read trader.in_scope_realized_pnl."""

    in_scope_realized_pnl: Optional[float] = UNSET
    """The wallet's realized P&L in USD on sports and esports markets, the figure the 0xinsider profile shows: the
    record behind pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}, to cents. Distinct from this position's
    position_unrealized_pnl. For a graded wallet it is read from the latest grading pass, so it can trail that figure
    until the next pass. Omitted until 0xinsider has computed the wallet's record (#29953)."""

    markets_traded: Optional[int] = UNSET
    """Sports and esports markets on the wallet's record, pnl.in_scope.markets on GET /api/v1/trader/{address}. Since
    2026-10-27 it no longer counts other markets (#29953). Absent when the wallet has no record."""


class Trader0XinsiderComLargePositionsApiDict(TypedDict):
    id: str
    address: str
    username: NotRequired[str]
    grade: NotRequired[GradeOrStr]
    win_rate: NotRequired[float]
    pnl: NotRequired[float]
    in_scope_realized_pnl: NotRequired[float]
    markets_traded: NotRequired[int]
