from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.webhook_event_type import WebhookEventTypeOrStr
from .large_trade_subscription_filters import LargeTradeSubscriptionFilters, LargeTradeSubscriptionFiltersDict


class CreateWebhookRequest(SdkBaseModel):
    name: str
    url: str
    """Public HTTPS callback URL on the default port 443. Local, private, and internal targets are rejected, as is any
    explicit port other than 443 and any URL carrying credentials. Each user's URLs are unique after normalizing HTTPS
    scheme/host case, trailing DNS dots and port 443; path/query case is preserved. Pending verification and
    PATCH-disabled endpoints still reserve their stored URL. The destination must answer the signed webhook.verification
    challenge with a 2xx before POST /api/v1/webhooks/{id}/verify can activate the endpoint."""

    event_types: list[WebhookEventTypeOrStr]
    trade_filters: Optional[LargeTradeSubscriptionFilters] = UNSET
    """All present fields narrow large_trade_inserted_v2 delivery. Grade is observed at publication; ungraded trades do
    not match min_grade. An empty object matches every large trade."""


class CreateWebhookRequestDict(TypedDict):
    name: str
    url: str
    event_types: list[WebhookEventTypeOrStr]
    trade_filters: NotRequired[LargeTradeSubscriptionFiltersDict]
