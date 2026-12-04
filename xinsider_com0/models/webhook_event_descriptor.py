from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status0_xinsider_com_webhooks_api import Status0XinsiderComWebhooksApiOrStr
from .enums.webhook_event_type import WebhookEventTypeOrStr


class WebhookEventDescriptor(SdkBaseModel):
    """Self-describing entry in the webhook event catalog: the event type a subscriber lists in event_types, when it
    fires, the data payload shape, and whether it currently fires (active) or is reserved (dormant, subscribable but not
    yet delivered). Pro-only event types (large_trades_inserted, whale_trades_inserted, wallet_grade_changed,
    suspicious_trade_flagged, insider_radar_flag_raised, sharp_money_flow_detected, smart_money_flow_detected) only
    deliver to API keys on an active Pro subscription. Export lifecycle event types (export_job_ready,
    export_job_failed, export_job_expired, export_job_cancelled) are owner-scoped to the API-key account that created
    the export and contain no download URL; use the authorized export status/download routes. Some entries are two
    spellings of one event: large_trades_inserted and whale_trades_inserted, trader_synced and whale_trader_synced,
    suspicious_trade_flagged and insider_radar_flag_raised, sharp_money_flow_detected and smart_money_flow_detected.
    Either spelling subscribes, and an endpoint receives deliveries under the spelling it registered. The deprecated
    spellings (whale_trades_inserted, whale_trader_synced, insider_radar_flag_raised, smart_money_flow_detected) reach
    their sunset on 2027-02-01 (#29352); register the canonical spelling."""

    id: WebhookEventTypeOrStr
    description: str
    """One-line description of when the event fires."""

    payload_shape: str
    """Short description of the data payload object's shape."""

    status: Status0XinsiderComWebhooksApiOrStr
    """active: the event has a firing producer callsite. dormant: advertised and subscribable, but does not yet enqueue
    any delivery."""


class WebhookEventDescriptorDict(TypedDict):
    id: WebhookEventTypeOrStr
    description: str
    payload_shape: str
    status: Status0XinsiderComWebhooksApiOrStr
