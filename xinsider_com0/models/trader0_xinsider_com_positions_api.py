from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.grade import GradeOrStr


class Trader0XinsiderComPositionsApi(SdkBaseModel):
    id: str
    """Prefixed ID (``trd_...``)."""

    address: str
    username: Optional[str] = UNSET
    grade: Optional[GradeOrStr] = UNSET
    win_rate: Optional[float] = UNSET
    """Sports and esports win rate as a ratio from 0 to 1 (0.62 means 62%): wins over the decided sports and esports
    markets on the wallet's record, the same figure as pnl.in_scope.win_rate and stats.win_rate on GET
    /api/v1/trader/{address}. Since 2026-10-27 it no longer counts other markets (#29953). Absent when the wallet has no
    record or no decided market."""

    pnl: Optional[float] = UNSET
    """Deprecated since 2026-10-27 and never sent. It was Polymarket's net total P&L over every Polymarket market of the
    wallet, and wallet figures cover sports and esports markets only (#29953). Read trader.in_scope_realized_pnl."""

    in_scope_realized_pnl: Optional[float] = UNSET
    """The wallet's realized P&L in USD on sports and esports markets, the figure the 0xinsider profile shows: the
    record behind pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}, to cents. For a graded wallet it is read
    from the latest grading pass, so it can trail that figure until the next pass. Omitted until 0xinsider has computed
    the wallet's record (#29953)."""

    markets: Optional[int] = UNSET
    """Sports and esports markets on the wallet's record, pnl.in_scope.markets on GET /api/v1/trader/{address}. Since
    2026-10-27 it no longer counts other markets (#29953). Absent when the wallet has no record."""

    wallet_age_days: Optional[float] = UNSET
    """Days since the wallet's first-seen time. For a wallet 0xinsider first recorded on or after March 21, 2026, that
    is when 0xinsider recorded it. For a wallet recorded earlier, it is usually the wallet's first Polymarket activity,
    so the age can run to years. It is not the wallet's on-chain age or the time of its first trade. Absent when the
    first-seen time is unknown."""

    is_new_wallet: bool
    """True when wallet_age_days is under the new-wallet threshold (30 days), which means 0xinsider first recorded the
    wallet in the last 30 days. False when wallet_age_days is absent. This public V1 field is first-seen recency, not
    the wallet's on-chain age."""


class Trader0XinsiderComPositionsApiDict(TypedDict):
    id: str
    address: str
    username: NotRequired[str]
    grade: NotRequired[GradeOrStr]
    win_rate: NotRequired[float]
    pnl: NotRequired[float]
    in_scope_realized_pnl: NotRequired[float]
    markets: NotRequired[int]
    wallet_age_days: NotRequired[float]
    is_new_wallet: bool
