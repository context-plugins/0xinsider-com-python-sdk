from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class EventReplayFreshness(SdkBaseModel):
    status: Literal["observed"] = "observed"
    observed_at: RFC3339DateTime


class EventReplayFreshnessDict(TypedDict):
    status: Literal["observed"]
    observed_at: RFC3339DateTime
