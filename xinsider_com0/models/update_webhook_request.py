from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.webhook_event_type import WebhookEventTypeOrStr
from .large_trade_subscription_filters import LargeTradeSubscriptionFilters, LargeTradeSubscriptionFiltersDict


class UpdateWebhookRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    url: Optional[str] = UNSET
    """Replacement public HTTPS callback URL on the default port 443, validated and checked for uniqueness exactly like
    the create url. HTTPS scheme/host case, trailing DNS dots and port 443 normalize; path/query case is preserved.
    Changing it resets status to pending_verification and returns a new verification token; the new destination must
    pass the verification challenge before deliveries resume."""

    event_types: Optional[list[WebhookEventTypeOrStr]] = UNSET
    trade_filters: Optional[LargeTradeSubscriptionFilters] = UNSET
    """All present fields narrow large_trade_inserted_v2 delivery. Grade is observed at publication; ungraded trades do
    not match min_grade. An empty object matches every large trade."""

    enabled: Optional[bool] = UNSET


class UpdateWebhookRequestDict(TypedDict):
    name: NotRequired[str]
    url: NotRequired[str]
    event_types: NotRequired[list[WebhookEventTypeOrStr]]
    trade_filters: NotRequired[LargeTradeSubscriptionFiltersDict]
    enabled: NotRequired[bool]
