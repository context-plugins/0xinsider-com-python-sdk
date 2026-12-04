from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """FROZEN: an existing value never changes meaning. request_timeout (408, #16146) was added the way
    insufficient_scope was: the handler did not answer inside the server's 30-second timeout. Retry-After and retry_at
    ride on it only for a safe method (GET, HEAD); a timed-out mutation may have completed, so check its state and reuse
    its Idempotency-Key."""

    BAD_REQUEST = "bad_request"
    INVALID_API_KEY = "invalid_api_key"
    SUBSCRIPTION_REQUIRED = "subscription_required"
    FORBIDDEN = "forbidden"
    INSUFFICIENT_SCOPE = "insufficient_scope"
    NOT_FOUND = "not_found"
    ACCOUNT_LOCKED = "account_locked"
    RATE_LIMITED = "rate_limited"
    RATE_LIMIT_UNAVAILABLE = "rate_limit_unavailable"
    INTERNAL_ERROR = "internal_error"
    REQUEST_TIMEOUT = "request_timeout"
    ENDPOINT_RETIRED = "endpoint_retired"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]
