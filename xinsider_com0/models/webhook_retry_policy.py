from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WebhookRetryPolicy(SdkBaseModel):
    max_attempts: Literal[8] = 8
    terminal_status: Literal["dead_letter"] = "dead_letter"
    retry_horizon_seconds: Literal[7380] = 7380
    """Total wait from a delivery's first failed attempt to its last retry: 60, 120, 240, 480, 960, 1920 and 3600
    seconds. A delivery still failing after that is dead_letter."""

    disable_after_consecutive_failures: Literal[8] = 8
    """Consecutive failed attempts, across all of this endpoint's deliveries, after which the endpoint is disabled and
    its queued deliveries are dead-lettered. Any successful attempt resets the count."""


class WebhookRetryPolicyDict(TypedDict):
    max_attempts: Literal[8]
    terminal_status: Literal["dead_letter"]
    retry_horizon_seconds: Literal[7380]
    disable_after_consecutive_failures: Literal[8]
