from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.retry_schedule_reason import RetryScheduleReasonOrStr
from .enums.webhook_event_type import WebhookEventTypeOrStr


class WebhookDelivery(SdkBaseModel):
    """Owner-scoped view of one webhook delivery attempt. Deliberately omits the request body and the endpoint signing
    secret: a delivery log never re-exposes the payload or any secret material."""

    id: int
    object_: Literal["webhook_delivery"] = Field(default="webhook_delivery", alias="object")
    event_id: str
    """Stable event id for this delivery; identical across retries of the same logical event."""

    event_type: WebhookEventTypeOrStr
    status: str
    """Delivery lifecycle state (e.g. pending, delivered, dead_letter)."""

    attempt_count: int
    """Number of delivery attempts made so far."""

    last_response_status: Optional[int] = UNSET
    """HTTP status code of the most recent delivery attempt. Omitted until a response (or transport error) has been
    recorded."""

    last_error: Optional[str] = UNSET
    """Short description of the most recent delivery failure. Omitted when the last attempt succeeded or none has
    failed."""

    delivered_at: Optional[RFC3339DateTime] = UNSET
    """When the delivery was first accepted by the destination. Omitted until a delivery succeeds."""

    next_attempt_at: RFC3339DateTime | None
    """When the next delivery attempt is due, for a delivery whose status is pending or retry. null while an attempt is
    in flight (processing) and once the delivery is terminal (delivered or dead_letter)."""

    retry_schedule_reason: RetryScheduleReasonOrStr | None
    """Why next_attempt_at was scheduled: receiver_retry_after for an accepted Retry-After on a 408, 429, or 5xx
    response; transient_failure for a network or ordinary transient retry; permanent_or_auth_failure for another non-2xx
    response; manual_redelivery or configuration_changed for those queue actions. null while an attempt is in flight or
    once the delivery is terminal."""

    created_at: RFC3339DateTime


class WebhookDeliveryDict(TypedDict):
    id: int
    object_: Literal["webhook_delivery"]
    event_id: str
    event_type: WebhookEventTypeOrStr
    status: str
    attempt_count: int
    last_response_status: NotRequired[int]
    last_error: NotRequired[str]
    delivered_at: NotRequired[RFC3339DateTime]
    next_attempt_at: RFC3339DateTime | None
    retry_schedule_reason: RetryScheduleReasonOrStr | None
    created_at: RFC3339DateTime
