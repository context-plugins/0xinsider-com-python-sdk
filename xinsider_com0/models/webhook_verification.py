from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class WebhookVerification(SdkBaseModel):
    token: str
    """One-time verification token returned only on create or URL change. Pass it to POST /api/v1/webhooks/{id}/verify,
    which activates the endpoint only when the destination also answers the signed webhook.verification challenge with a
    2xx."""

    expires_at: RFC3339DateTime


class WebhookVerificationDict(TypedDict):
    token: str
    expires_at: RFC3339DateTime
