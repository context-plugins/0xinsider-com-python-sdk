from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusValue(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    READY = "ready"
    FAILED = "failed"
    RECONCILE_REQUIRED = "reconcile_required"
    EXPIRED = "expired"
    CANCEL_REQUESTED = "cancel_requested"
    CANCELLED = "cancelled"

    __str__ = str.__str__


StatusValueOrStr: TypeAlias = Annotated[StatusValue | str, open_enum_validator(StatusValue)]
