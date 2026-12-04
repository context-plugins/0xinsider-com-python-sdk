from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State0XinsiderComWebhooksApi(str, Enum):
    """queued/running are pending consent. verified means the same endpoint revision answered 2xx and activated
    atomically. failed/cancelled/expired are terminal and do not restart on polling or replay."""

    QUEUED = "queued"
    RUNNING = "running"
    VERIFIED = "verified"
    FAILED = "failed"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

    __str__ = str.__str__


State0XinsiderComWebhooksApiOrStr: TypeAlias = Annotated[
    State0XinsiderComWebhooksApi | str, open_enum_validator(State0XinsiderComWebhooksApi)
]
