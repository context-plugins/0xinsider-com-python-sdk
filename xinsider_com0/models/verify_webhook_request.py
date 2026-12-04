from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VerifyWebhookRequest(SdkBaseModel):
    verification_token: str
    """The one-time token returned on create or on a url change. It is necessary but not sufficient: the destination
    must also answer the signed webhook.verification challenge with a 2xx."""


class VerifyWebhookRequestDict(TypedDict):
    verification_token: str
