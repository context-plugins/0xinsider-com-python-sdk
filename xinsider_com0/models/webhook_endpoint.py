from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.webhook_event_type import WebhookEventTypeOrStr
from .enums.webhook_status import WebhookStatusOrStr
from .large_trade_subscription_filters import LargeTradeSubscriptionFilters, LargeTradeSubscriptionFiltersDict
from .webhook_retry_policy import WebhookRetryPolicy, WebhookRetryPolicyDict
from .webhook_secret_rotation import WebhookSecretRotation, WebhookSecretRotationDict
from .webhook_verification import WebhookVerification, WebhookVerificationDict


class WebhookEndpoint(SdkBaseModel):
    id: int
    object_: Literal["webhook"] = Field(default="webhook", alias="object")
    name: str
    url: str
    event_types: list[WebhookEventTypeOrStr]
    trade_filters: LargeTradeSubscriptionFilters
    """All present fields narrow large_trade_inserted_v2 delivery. Grade is observed at publication; ungraded trades do
    not match min_grade. An empty object matches every large trade."""

    status: WebhookStatusOrStr
    verified_at: RFC3339DateTime | None
    verification_token_expires_at: RFC3339DateTime
    failure_count: int
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    retry_policy: WebhookRetryPolicy
    secret_rotation: WebhookSecretRotation
    signing_secret: Optional[str] = UNSET
    """Returned only on create, immediate rotate-secret, staged rotate-secret/prepare, or staged rotate-secret/activate.
    Never returned by list, get, update, delete, verify, or retire."""

    verification: Optional[WebhookVerification] = UNSET


class WebhookEndpointDict(TypedDict):
    id: int
    object_: Literal["webhook"]
    name: str
    url: str
    event_types: list[WebhookEventTypeOrStr]
    trade_filters: LargeTradeSubscriptionFiltersDict
    status: WebhookStatusOrStr
    verified_at: RFC3339DateTime | None
    verification_token_expires_at: RFC3339DateTime
    failure_count: int
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    retry_policy: WebhookRetryPolicyDict
    secret_rotation: WebhookSecretRotationDict
    signing_secret: NotRequired[str]
    verification: NotRequired[WebhookVerificationDict]
