from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateWebhookVerificationAttemptRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    verification_token: str
    """The original one-time token returned by webhook creation or a URL change. Sent only in the request body and
    signed receiver challenge."""


class CreateWebhookVerificationAttemptRequestDict(TypedDict):
    verification_token: str
