from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .webhook_endpoint import WebhookEndpoint, WebhookEndpointDict


class ApiV1WebhooksRotateSecretActivateResponse(SdkBaseModel):
    object_: Literal["webhook"] = Field(default="webhook", alias="object")
    data: WebhookEndpoint
    meta: ResponseMeta


class ApiV1WebhooksRotateSecretActivateResponseDict(TypedDict):
    object_: Literal["webhook"]
    data: WebhookEndpointDict
    meta: ResponseMetaDict
