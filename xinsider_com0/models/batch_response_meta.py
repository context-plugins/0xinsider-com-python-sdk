from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_rate_limit_meta import BatchRateLimitMeta, BatchRateLimitMetaDict


class BatchResponseMeta(SdkBaseModel):
    request_id: str
    """Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    accounting row and its log lines."""

    cached: bool
    total_items: int
    successful_items: int
    failed_items: int
    request_cost: int
    """Number of batch item units reserved before execution."""

    rate_limit: BatchRateLimitMeta


class BatchResponseMetaDict(TypedDict):
    request_id: str
    cached: bool
    total_items: int
    successful_items: int
    failed_items: int
    request_cost: int
    rate_limit: BatchRateLimitMetaDict
