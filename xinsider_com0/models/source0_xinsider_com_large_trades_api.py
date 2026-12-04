from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Source0XinsiderComLargeTradesApi(SdkBaseModel):
    kind: Literal["local_replay"] = "local_replay"
    table: Literal["whale_alerts"] = "whale_alerts"
    provider_fetch_at_request_time: Literal[False] = False


class Source0XinsiderComLargeTradesApiDict(TypedDict):
    kind: Literal["local_replay"]
    table: Literal["whale_alerts"]
    provider_fetch_at_request_time: Literal[False]
