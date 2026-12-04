from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Outcome0XinsiderComWebhooksApi(str, Enum):
    """Sanitized last observation. Null before an observation; queued retries may retain their previous failure
    outcome."""

    VERIFIED = "verified"
    TARGET_REJECTED = "target_rejected"
    CHALLENGE_TIMEOUT = "challenge_timeout"
    TRANSPORT_FAILED = "transport_failed"
    RECEIVER_REJECTED = "receiver_rejected"
    TOKEN_EXPIRED = "token_expired"
    ENDPOINT_CHANGED = "endpoint_changed"
    OWNER_REVOKED = "owner_revoked"
    ATTEMPTS_EXHAUSTED = "attempts_exhausted"
    INTERNAL_ERROR = "internal_error"

    __str__ = str.__str__


Outcome0XinsiderComWebhooksApiOrStr: TypeAlias = Annotated[
    Outcome0XinsiderComWebhooksApi | str, open_enum_validator(Outcome0XinsiderComWebhooksApi)
]
