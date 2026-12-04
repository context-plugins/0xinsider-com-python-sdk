from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .category_win_record import CategoryWinRecord, CategoryWinRecordDict
from .enums.category_win_rate_status import CategoryWinRateStatusOrStr
from .enums.grade0_xinsider_com_markets_api import Grade0XinsiderComMarketsApiOrStr
from .enums.side_market_holder import SideMarketHolderOrStr
from .holder_category_evidence import HolderCategoryEvidence, HolderCategoryEvidenceDict


class MarketHolder(SdkBaseModel):
    id: str
    """Composite ``pos_<wallet>:<condition_id>:<outcome_index>``, the same id ``GET /api/v1/positions`` gives this
    leg."""

    trader_id: str
    """``trd_``-prefixed trader id, accepted by ``GET /api/v1/trader/{address}``."""

    address: str
    """Lowercased proxy wallet."""

    name: str | None
    """Polymarket's public display name from the same holder snapshot; null for a private wallet, which the provider
    redacts at the source."""

    side: SideMarketHolderOrStr
    """The outcome this wallet nets to. A wallet holding both outcomes is listed once, on its net side; see
    ``other_outcome_shares``."""

    token_id: str | None
    """Polymarket CLOB token id (ERC1155 asset id, decimal string) for ``side``; null when the market has no stored
    token id."""

    grade: Grade0XinsiderComMarketsApiOrStr | None
    """All-time trader grade. This route lists the S/A/B cohort only, the same cohort a Pick of the Day roster lists."""

    shares: float
    """Shares held on ``side``, from the complete provider scan."""

    current_value_usd: float | None
    """Polymarket's own currentValue for this leg, in USD. Null when the snapshot predates the value map."""

    other_outcome_shares: Optional[float] = UNSET
    """Shares on the other outcome when the wallet holds both. Absent when the wallet is one-sided."""

    last_traded_at: RFC3339DateTime | None
    """The wallet's last recorded trade anywhere, null when unknown."""

    category_win_rate: Optional[float] = UNSET
    """This wallet's win rate in the market's canonical category (``market.category``): the share of its resolved
    markets in that category whose realized P&L closed positive, as a 0..1 fraction. Present only with
    ``category_win_rate_status`` = ``measured``. The same read ``GET /api/v1/trader/{address}/categories`` serves per
    wallet."""

    category_win_record: Optional[CategoryWinRecord] = UNSET
    """The two counts ``category_win_rate`` is the ratio of, from the same row: ``wins / decided`` equals the rate.
    Every resolved Polymarket market the wallet traded in the market's canonical category, at any position size, rebuilt
    daily. Present only with ``category_win_rate_status`` = ``measured``."""

    category_avg_price: Optional[float] = UNSET
    """The wallet's average entry price in the market's canonical category, as a 0..1 fraction of $1 (0.98 is 98 cents).
    Its sample is the wallet's settled markets in that category of $20 or more where it bought one side at a known
    price, so it can differ from the ``category_win_record`` sample. A wallet that buys near-certain outcomes wins
    almost every time, so read the win rate beside this price. Present only with ``category_win_rate_status`` =
    ``measured``, and only when that sample has at least 5 markets. When ``category_win_rate_game`` is present the price
    is still the whole ``category`` bucket's: this field has no per-game or per-league price. Absent otherwise and on
    payloads predating the field."""

    category_win_rate_game: Optional[str] = UNSET
    """Where ``category_win_rate`` and ``category_win_record`` were measured: for an esports market the game (``LoL``,
    ``CS2``, ``Dota 2``, ``Valorant``, ``Call of Duty``, ``Honor of Kings``, ``Mobile Legends: Bang Bang``,
    ``Overwatch``, ``Rainbow Six Siege``, ``Rocket League`` or ``StarCraft II``), and for a market in a registered
    league that league, by the name Pick of the Day uses for it (``NBA``, ``NFL``, ``NHL``, ``MLB``, ``UFC``, ``ATP``,
    ``WTA``, ``LaLiga``, ``Premier League``, ``Serie A``, ``UEFA Champions League``, ``MLS`` and the other registered
    leagues). Present only when the wallet's record there clears the 5-resolved-market floor, in which case the rate and
    record are the game's or league's rather than the whole ``category`` bucket's. Absent when the rate is the bucket's
    (the wallet's history there is under the floor, or the competition is not a registered league), on every other
    market, and beside every non-measured status. Label the rate with this when present and with the market's
    ``category`` otherwise."""

    category_win_rate_status: CategoryWinRateStatusOrStr
    """Why ``category_win_rate`` is present or absent: ``measured`` (rate present), ``not_enough_data`` (under the floor
    of 5 decided markets in the category), or ``unavailable`` (the market has no canonical category, or the read failed;
    retry later). Always present on this route."""

    category_evidence: Optional[HolderCategoryEvidence] = UNSET
    """Current category evidence, independent of the global grade. Pick of the Day stamps only the served display
    roster; frozen entry snapshots remain unchanged."""

    wallet_age_days: OptionalNullable[float] = UNSET
    """Whole days since this wallet's first trade, rounded down (3.6 days reads 3), so it changes once a day, not on
    every request. The five badge fields are present together, only for a wallet that draws at least one badge."""

    is_new_wallet: Optional[bool] = UNSET
    """True when the wallet's first trade was under 30 days ago."""

    markets_traded: OptionalNullable[int] = UNSET
    """Distinct markets the wallet has traded."""

    is_bot: Optional[bool] = UNSET
    """True when the wallet is flagged as automated."""

    x_username: OptionalNullable[str] = UNSET
    """The wallet's X handle without the @, when linked."""


class MarketHolderDict(TypedDict):
    id: str
    trader_id: str
    address: str
    name: str | None
    side: SideMarketHolderOrStr
    token_id: str | None
    grade: Grade0XinsiderComMarketsApiOrStr | None
    shares: float
    current_value_usd: float | None
    other_outcome_shares: NotRequired[float]
    last_traded_at: RFC3339DateTime | None
    category_win_rate: NotRequired[float]
    category_win_record: NotRequired[CategoryWinRecordDict]
    category_avg_price: NotRequired[float]
    category_win_rate_game: NotRequired[str]
    category_win_rate_status: CategoryWinRateStatusOrStr
    category_evidence: NotRequired[HolderCategoryEvidenceDict]
    wallet_age_days: NotRequired[float | None]
    is_new_wallet: NotRequired[bool]
    markets_traded: NotRequired[int | None]
    is_bot: NotRequired[bool]
    x_username: NotRequired[str | None]
