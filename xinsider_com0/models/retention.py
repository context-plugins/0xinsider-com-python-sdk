from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Retention(SdkBaseModel):
    status: Literal["durable_database"] = "durable_database"
    retained_events: int
    cursor_expired: Literal[False] = False


class RetentionDict(TypedDict):
    status: Literal["durable_database"]
    retained_events: int
    cursor_expired: Literal[False]
