from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XinsiderComWebhooksApi(str, Enum):
    """active: the event has a firing producer callsite. dormant: advertised and subscribable, but does not yet enqueue
    any delivery."""

    ACTIVE = "active"
    DORMANT = "dormant"

    __str__ = str.__str__


Status0XinsiderComWebhooksApiOrStr: TypeAlias = Annotated[
    Status0XinsiderComWebhooksApi | str, open_enum_validator(Status0XinsiderComWebhooksApi)
]
