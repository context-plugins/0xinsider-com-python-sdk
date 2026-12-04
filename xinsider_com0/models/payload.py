from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Payload(SdkBaseModel):
    """What the event announces. Every field is present on every event; a field added later is additive, so a client
    tolerates keys it does not know."""

    count: int
    """Whale trades this event announces. One event is minted per stored whale trade, so this is 1."""

    whale_alert_id: int
    """The raw whale_alerts.id of the trade, the same number as sequence. GET /api/v1/whale-trades/{id} accepts it and
    returns the trade with its wallet, grade, size, price and market."""

    condition_id: str
    """The Polymarket condition id of the market the trade was in."""

    trader_id: int
    """0xinsider's numeric id for the wallet's trader row. It is not the trd_ id, which is derived from the address;
    read the address and grade from the whale trade."""

    platform: Literal["polymarket"] = "polymarket"
    """Provider discriminator. Polymarket only."""


class PayloadDict(TypedDict):
    count: int
    whale_alert_id: int
    condition_id: str
    trader_id: int
    platform: Literal["polymarket"]
