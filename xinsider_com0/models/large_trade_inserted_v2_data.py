from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.grade0_xinsider_com_webhooks_api import Grade0XinsiderComWebhooksApiOrStr
from .enums.side import SideOrStr


class LargeTradeInsertedV2Data(SdkBaseModel):
    """``large_trade_inserted_v2`` data (Pro and Max): one large trade, with the trade itself. The three amounts are
    decimal strings that keep the stored precision: parse them with a decimal library when the exact value matters. The
    endpoint's ``trade_filters`` decide which trades it receives."""

    event_id: str
    """Stable identity of this trade's event. It equals the envelope ``id``, and the ``id`` of the same event on ``GET
    /api/v1/events/feed/since``."""

    whale_alert_id: int
    """Numeric id of the trade. ``GET /api/v1/large-trades/{id}`` accepts it."""

    condition_id: str
    """Polymarket condition id of the market."""

    trader_id: int
    """0xinsider's numeric id for the wallet."""

    wallet: str
    """Address of the wallet that made the trade."""

    grade: Grade0XinsiderComWebhooksApiOrStr | None
    """The wallet's grade when the event was published; ``null`` when it has none."""

    size_usd: str
    """USD notional of the trade; decimal string."""

    shares: str
    """Shares traded; decimal string."""

    price: str
    """Price paid per share; decimal string."""

    side: SideOrStr
    outcome_index: int
    """Polymarket's index of the outcome traded."""

    traded_at: RFC3339DateTime
    """When the trade filled on Polymarket. The envelope's ``created_at`` is this instant."""

    platform: Literal["polymarket"] = "polymarket"


class LargeTradeInsertedV2DataDict(TypedDict):
    event_id: str
    whale_alert_id: int
    condition_id: str
    trader_id: int
    wallet: str
    grade: Grade0XinsiderComWebhooksApiOrStr | None
    size_usd: str
    shares: str
    price: str
    side: SideOrStr
    outcome_index: int
    traded_at: RFC3339DateTime
    platform: Literal["polymarket"]
