from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformCapabilityStatus(str, Enum):
    """Every capability the API serves reports supported. The field names a per-capability status so a client can branch
    on coverage; no other value is emitted."""

    SUPPORTED = "supported"

    __str__ = str.__str__


PlatformCapabilityStatusOrStr: TypeAlias = Annotated[
    PlatformCapabilityStatus | str, open_enum_validator(PlatformCapabilityStatus)
]
