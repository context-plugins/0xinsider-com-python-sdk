from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_webhook_secret_rotation import StatusWebhookSecretRotationOrStr


class WebhookSecretRotation(SdkBaseModel):
    status: StatusWebhookSecretRotationOrStr
    """idle when no staged rotation exists, pending after prepare, and overlap after activate while both signing secrets
    are accepted."""

    overlap_expires_at: RFC3339DateTime | None
    """When the previous signing secret stops being emitted and accepted. null outside the overlap phase."""


class WebhookSecretRotationDict(TypedDict):
    status: StatusWebhookSecretRotationOrStr
    overlap_expires_at: RFC3339DateTime | None
