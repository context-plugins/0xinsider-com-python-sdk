from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .category_win_record0_xinsider_com_pick_of_the_day_api import (
    CategoryWinRecord0XinsiderComPickOfTheDayApi,
    CategoryWinRecord0XinsiderComPickOfTheDayApiDict,
)
from .enums.category_win_rate_status0_xinsider_com_pick_of_the_day_api import (
    CategoryWinRateStatus0XinsiderComPickOfTheDayApiOrStr,
)


class PickHolder(SdkBaseModel):
    address: str
    name: str | None
    grade: str | None
    """All-time trader grade (S, A, B, C, D, F)."""

    last_traded_at: RFC3339DateTime | None
    """The wallet's most recent recorded trade time, stamped at serve time from its current trader record rather than
    frozen with the pick. Always sent; null when no trade time is recorded."""

    profile_segment: Optional[str] = UNSET
    """0xinsider profile path segment this wallet links to: ``@<username>`` when that username resolves to this wallet
    alone, otherwise the lowercase wallet. Percent-encode the part after ``@`` and append to
    ``https://0xinsider.com/profile/``. Stamped at serve time; absent on a body cached before the field shipped."""

    shares: float
    entry_value_usd: Optional[float] = UNSET
    """USD entry value of this wallet's position: ``shares`` times the pick's frozen ``backed_price``. An entry
    valuation, never a live balance or the provider's current value. Omitted when the holder snapshot has no valid
    price."""

    category_win_rate: Optional[float] = UNSET
    """This wallet's win rate in the pick's canonical category bucket (the pick's ``category`` field, e.g. Basketball --
    label the rate with it, never with the narrower ``display_category`` league, except when ``category_win_rate_game``
    is present, in which case the rate is that game's or league's and is labelled with it): the share of the wallet's
    resolved markets in that category whose realized P&L closed positive, as a 0..1 fraction. Present only with
    ``category_win_rate_status`` = ``measured``, on ``display_holders`` entries, and only when the wallet clears the
    resolved-market floor; recomputed at serve time from the current category read model, not frozen with the pick.
    Absent on ``holders`` entries, legacy rows, and payloads predating the field."""

    category_win_record: Optional[CategoryWinRecord0XinsiderComPickOfTheDayApi] = UNSET
    """The two counts ``category_win_rate`` is the ratio of, read from the same row: ``wins / decided`` equals the rate.
    Counts every resolved Polymarket market the wallet traded in the pick's canonical category (or in its game or
    league, when ``category_win_rate_game`` is present), at any position size; the counts are rebuilt daily. Present
    only with ``category_win_rate_status`` = ``measured``; absent otherwise and on payloads predating the field."""

    category_avg_price: Optional[float] = UNSET
    """The wallet's average entry price in the pick's canonical category, as a 0..1 fraction of $1 (0.98 is 98 cents).
    Its sample is the wallet's settled markets in that category of $20 or more where it bought one side at a known
    price, so it can differ from the ``category_win_record`` sample. A wallet that buys near-certain outcomes wins
    almost every time, so read the win rate beside this price. Present only with ``category_win_rate_status`` =
    ``measured``, and only when that sample has at least 5 markets. When ``category_win_rate_game`` is present the price
    is still the whole ``category`` bucket's: this field has no per-game or per-league price. Absent otherwise and on
    payloads predating the field."""

    category_win_rate_game: Optional[str] = UNSET
    """Where ``category_win_rate`` and ``category_win_record`` were measured, by the same name the pick's
    ``display_category`` uses for it: for an esports pick the game (``LoL``, ``CS2``, ``Dota 2``, ``Valorant``, ``Call
    of Duty``, ``Honor of Kings``, ``Mobile Legends: Bang Bang``, ``Overwatch``, ``Rainbow Six Siege``, ``Rocket
    League`` or ``StarCraft II``), and for a pick in a registered league that league (``NBA``, ``NFL``, ``NHL``,
    ``MLB``, ``UFC``, ``ATP``, ``WTA``, ``LaLiga``, ``Premier League``, ``Serie A``, ``UEFA Champions League``, ``MLS``
    and the other registered leagues). Present only when the wallet's record there clears the 5-resolved-market floor,
    in which case the rate and record are the game's or league's rather than the whole ``category`` bucket's. Absent
    when the rate is the bucket's (the wallet's history there is under the floor, or the competition is not a registered
    league), on every other pick, beside every non-measured status, and on payloads predating the field. Label the rate
    with this when present and with ``category`` otherwise."""

    category_win_rate_status: Optional[CategoryWinRateStatus0XinsiderComPickOfTheDayApiOrStr] = UNSET
    """Why ``category_win_rate`` is present or absent on a ``display_holders`` entry: ``measured`` (rate present),
    ``not_enough_data`` (the wallet is below the resolved-market floor of 5 in the category), or ``unavailable`` (the
    annotation read failed; retry later). Absent entirely on ``holders`` entries, legacy rows, and payloads predating
    the field -- absence means the roster was never annotated, not a small sample."""

    wallet_age_days: OptionalNullable[float] = UNSET
    """Whole days since this wallet's first trade, rounded down (3.6 days reads 3), so it changes once a day, not on
    every request, and the pick's ETag holds between requests. Stamped at serve time from the wallet's current trader
    record, never frozen with the pick. The five badge fields are present together, and only for a wallet that carries
    at least one badge; all absent means no badge, or a body cached before the fields shipped."""

    is_new_wallet: Optional[bool] = UNSET
    """True when the wallet's first trade was under 30 days ago. Stamped at serve time from the wallet's current trader
    record, never frozen with the pick. The five badge fields are present together, and only for a wallet that carries
    at least one badge; all absent means no badge, or a body cached before the fields shipped."""

    markets_traded: OptionalNullable[int] = UNSET
    """Distinct markets this wallet has traded. Stamped at serve time from the wallet's current trader record, never
    frozen with the pick. The five badge fields are present together, and only for a wallet that carries at least one
    badge; all absent means no badge, or a body cached before the fields shipped."""

    is_bot: Optional[bool] = UNSET
    """True when the wallet has traded 10,000 or more distinct markets, the breadth floor 0xinsider uses to mark
    automated wallets. It is a breadth rule, not proof of automation. Stamped at serve time from the wallet's current
    trader record, never frozen with the pick. The five badge fields are present together, and only for a wallet that
    carries at least one badge; all absent means no badge, or a body cached before the fields shipped."""

    x_username: OptionalNullable[str] = UNSET
    """The wallet's X handle from its Polymarket profile, normalized to 1-15 characters of [A-Za-z0-9_] with no ``@``.
    Link it as ``https://x.com/<handle>``. Stamped at serve time from the wallet's current trader record, never frozen
    with the pick. The five badge fields are present together, and only for a wallet that carries at least one badge;
    all absent means no badge, or a body cached before the fields shipped."""


class PickHolderDict(TypedDict):
    address: str
    name: str | None
    grade: str | None
    last_traded_at: RFC3339DateTime | None
    profile_segment: NotRequired[str]
    shares: float
    entry_value_usd: NotRequired[float]
    category_win_rate: NotRequired[float]
    category_win_record: NotRequired[CategoryWinRecord0XinsiderComPickOfTheDayApiDict]
    category_avg_price: NotRequired[float]
    category_win_rate_game: NotRequired[str]
    category_win_rate_status: NotRequired[CategoryWinRateStatus0XinsiderComPickOfTheDayApiOrStr]
    wallet_age_days: NotRequired[float | None]
    is_new_wallet: NotRequired[bool]
    markets_traded: NotRequired[int | None]
    is_bot: NotRequired[bool]
    x_username: NotRequired[str | None]
