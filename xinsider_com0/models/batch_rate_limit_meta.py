from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchRateLimitMeta(SdkBaseModel):
    basis: Literal["batch_items_per_minute"] = "batch_items_per_minute"
    limit: int
    """The batch item budget per minute for the caller's plan: 2500 item units on Pro, 5000 on Max. The same number
    X-Batch-RateLimit-Limit reports."""

    remaining: int
    reset: int
    """Unix timestamp when the batch item window resets."""


class BatchRateLimitMetaDict(TypedDict):
    basis: Literal["batch_items_per_minute"]
    limit: int
    remaining: int
    reset: int
