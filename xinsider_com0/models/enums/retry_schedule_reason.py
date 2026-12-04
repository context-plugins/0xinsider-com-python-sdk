from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RetryScheduleReason(str, Enum):
    """Why next_attempt_at was scheduled: receiver_retry_after for an accepted Retry-After on a 408, 429, or 5xx
    response; transient_failure for a network or ordinary transient retry; permanent_or_auth_failure for another non-2xx
    response; manual_redelivery or configuration_changed for those queue actions. null while an attempt is in flight or
    once the delivery is terminal."""

    RECEIVER_RETRY_AFTER = "receiver_retry_after"
    TRANSIENT_FAILURE = "transient_failure"
    PERMANENT_OR_AUTH_FAILURE = "permanent_or_auth_failure"
    MANUAL_REDELIVERY = "manual_redelivery"
    CONFIGURATION_CHANGED = "configuration_changed"

    __str__ = str.__str__


RetryScheduleReasonOrStr: TypeAlias = Annotated[RetryScheduleReason | str, open_enum_validator(RetryScheduleReason)]
