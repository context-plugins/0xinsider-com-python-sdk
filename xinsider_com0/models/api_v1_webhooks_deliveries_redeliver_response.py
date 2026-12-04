from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .webhook_delivery import WebhookDelivery, WebhookDeliveryDict


class ApiV1WebhooksDeliveriesRedeliverResponse(SdkBaseModel):
    object_: Literal["webhook_delivery"] = Field(default="webhook_delivery", alias="object")
    data: WebhookDelivery
    """Owner-scoped view of one webhook delivery attempt. Deliberately omits the request body and the endpoint signing
    secret: a delivery log never re-exposes the payload or any secret material."""

    meta: ResponseMeta


class ApiV1WebhooksDeliveriesRedeliverResponseDict(TypedDict):
    object_: Literal["webhook_delivery"]
    data: WebhookDeliveryDict
    meta: ResponseMetaDict
