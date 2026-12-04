from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RateLimit(SdkBaseModel):
    used: int
    limit: int
    """The per-minute window's limit for the caller's plan: 100 requests on Pro, 200 on Max. The same number
    RateLimit-Limit reports on a counted request."""

    remaining: int
    reset_at: int
    window_seconds: int


class RateLimitDict(TypedDict):
    used: int
    limit: int
    remaining: int
    reset_at: int
    window_seconds: int
