from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EventReplaySource(SdkBaseModel):
    kind: Literal["local_durable_replay"] = "local_durable_replay"
    producer_family: Literal["whale_trades"] = "whale_trades"
    owner: Literal["whale_alerts"] = "whale_alerts"
    provider_fetch_at_request_time: Literal[False] = False


class EventReplaySourceDict(TypedDict):
    kind: Literal["local_durable_replay"]
    producer_family: Literal["whale_trades"]
    owner: Literal["whale_alerts"]
    provider_fetch_at_request_time: Literal[False]
