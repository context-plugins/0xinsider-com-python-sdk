from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.outcome0_xinsider_com_webhooks_api import Outcome0XinsiderComWebhooksApiOrStr
from .enums.state0_xinsider_com_webhooks_api import State0XinsiderComWebhooksApiOrStr


class WebhookVerificationAttempt(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: UUID
    object_: Literal["webhook_verification_attempt"] = Field(default="webhook_verification_attempt", alias="object")
    webhook_id: int
    state: State0XinsiderComWebhooksApiOrStr
    """queued/running are pending consent. verified means the same endpoint revision answered 2xx and activated
    atomically. failed/cancelled/expired are terminal and do not restart on polling or replay."""

    outcome: Outcome0XinsiderComWebhooksApiOrStr | None
    """Sanitized last observation. Null before an observation; queued retries may retain their previous failure
    outcome."""

    attempt_count: int
    max_attempts: Literal[4] = 4
    expires_at: RFC3339DateTime
    """Earlier of the verification-token deadline and 15 minutes after admission. Activation is forbidden at or after
    this instant."""

    next_attempt_at: RFC3339DateTime | None
    """Scheduled retry/admission time while queued; null while running or terminal."""

    last_response_status: int | None
    """Actual receiver HTTP status, when one arrived. No receiver response body or resolved address is returned."""

    started_at: RFC3339DateTime | None
    completed_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status_url: str
    """Relative authorized API path for this attempt. Uses the same bearer credential as admission."""


class WebhookVerificationAttemptDict(TypedDict):
    id: UUID
    object_: Literal["webhook_verification_attempt"]
    webhook_id: int
    state: State0XinsiderComWebhooksApiOrStr
    outcome: Outcome0XinsiderComWebhooksApiOrStr | None
    attempt_count: int
    max_attempts: Literal[4]
    expires_at: RFC3339DateTime
    next_attempt_at: RFC3339DateTime | None
    last_response_status: int | None
    started_at: RFC3339DateTime | None
    completed_at: RFC3339DateTime | None
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status_url: str
