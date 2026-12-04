from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .webhook_delivery import WebhookDelivery, WebhookDeliveryDict


class ApiV1WebhooksDeliveriesResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[WebhookDelivery]
    has_more: bool
    next_cursor: Optional[str] = UNSET
    total: Optional[int] = UNSET
    meta: ResponseMeta


class ApiV1WebhooksDeliveriesResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[WebhookDeliveryDict]
    has_more: bool
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    meta: ResponseMetaDict
