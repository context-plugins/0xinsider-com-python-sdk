from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .trader_category_record import TraderCategoryRecord, TraderCategoryRecordDict


class TraderCategoryRecords(SdkBaseModel):
    id: str
    """Prefixed trader id (trd_<wallet>)."""

    address: str
    """Resolved wallet address, lowercased."""

    basis: Literal["settled_markets_all_sizes"] = "settled_markets_all_sizes"
    """Which sample the counts come from: every settled market in the category, at any position size. category_strengths
    on the trader endpoint reads the floored calibration sample instead, so the two differ in both directions: measured
    on production 2026-09-22 over the 122,497 wallet-category pairs with at least 20 decided markets on both bases, the
    floored rate was higher in 56.5% of pairs and lower in 34.5%, median +0.6 points, p10 -4.6, p90 +9.8, with 14.0% of
    pairs 10 points apart or more. Neither corrects the other."""

    min_decided_for_win_rate: int
    """Decided markets a category needs before win_rate is served. Published so a caller can apply its own sample rule
    to the raw counts."""

    computed_at: RFC3339DateTime | None
    """When the served records were last rebuilt (RFC3339, Z): the newest stamp among every row served, game rows
    included, which the daily rebuild writes in one transaction. Null when the wallet has no record at all."""

    records: list[TraderCategoryRecord]
    """One entry per canonical category with at least one decided market, ordered by decided descending then category. A
    category with no decided market is omitted. The Esports entry carries its per-game records in games."""


class TraderCategoryRecordsDict(TypedDict):
    id: str
    address: str
    basis: Literal["settled_markets_all_sizes"]
    min_decided_for_win_rate: int
    computed_at: RFC3339DateTime | None
    records: list[TraderCategoryRecordDict]
