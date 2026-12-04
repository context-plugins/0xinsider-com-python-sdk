from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentityStatus(str, Enum):
    RESOLVED = "resolved"
    INFRASTRUCTURE = "infrastructure"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


IdentityStatusOrStr: TypeAlias = Annotated[IdentityStatus | str, open_enum_validator(IdentityStatus)]
