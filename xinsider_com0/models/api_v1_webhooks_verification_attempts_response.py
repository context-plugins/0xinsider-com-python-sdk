from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .webhook_verification_attempt import WebhookVerificationAttempt, WebhookVerificationAttemptDict


class ApiV1WebhooksVerificationAttemptsResponse(SdkBaseModel):
    object_: Literal["webhook_verification_attempt"] = Field(default="webhook_verification_attempt", alias="object")
    data: WebhookVerificationAttempt
    meta: ResponseMeta


class ApiV1WebhooksVerificationAttemptsResponseDict(TypedDict):
    object_: Literal["webhook_verification_attempt"]
    data: WebhookVerificationAttemptDict
    meta: ResponseMetaDict
