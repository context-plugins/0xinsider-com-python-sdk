from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class TopLargeTrade(SdkBaseModel):
    outcome: str | None
    """Provider outcome label for the traded side."""

    side: str | None
    """Trade direction (BUY or SELL), not the outcome side."""

    title: str | None
    """Market title."""

    size: float | None
    """Trade size in USD."""

    price: float | None
    """Trade price in provider [0, 1] units."""

    token_id: str | None
    """The Polymarket CLOB token id (ERC1155 asset id, decimal string) for the traded outcome; null when unavailable
    (e.g. unsynced markets)."""

    id: int | None
    """Whale trade id."""

    trade_time: RFC3339DateTime | None
    """Trade timestamp (UTC)."""

    market_category: str | None
    """Provider market category."""

    platform: Literal["polymarket"] = "polymarket"
    """Always polymarket, or null when the row carries no stored value."""

    name: str | None
    """Trader display name, when known."""

    pseudonym: str | None
    """Trader pseudonym, when no display name is known."""

    trader_grade: str | None
    """Trader grade (S-F) at snapshot time."""


class TopLargeTradeDict(TypedDict):
    outcome: str | None
    side: str | None
    title: str | None
    size: float | None
    price: float | None
    token_id: str | None
    id: int | None
    trade_time: RFC3339DateTime | None
    market_category: str | None
    platform: Literal["polymarket"]
    name: str | None
    pseudonym: str | None
    trader_grade: str | None
