from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DailyUsage(SdkBaseModel):
    """UTC-day usage count. Current V1 has no daily hard cap, so limit and remaining are null rather than
    synthesized."""

    used: int
    limit: int | None
    remaining: int | None
    reset_at: int
    window_seconds: int


class DailyUsageDict(TypedDict):
    used: int
    limit: int | None
    remaining: int | None
    reset_at: int
    window_seconds: int
