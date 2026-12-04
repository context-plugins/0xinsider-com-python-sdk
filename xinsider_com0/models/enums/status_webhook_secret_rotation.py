from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusWebhookSecretRotation(str, Enum):
    """idle when no staged rotation exists, pending after prepare, and overlap after activate while both signing secrets
    are accepted."""

    IDLE = "idle"
    PENDING = "pending"
    OVERLAP = "overlap"

    __str__ = str.__str__


StatusWebhookSecretRotationOrStr: TypeAlias = Annotated[
    StatusWebhookSecretRotation | str, open_enum_validator(StatusWebhookSecretRotation)
]
