from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceStatus(str, Enum):
    """Whether that half returned a truthful source body for this read."""

    OK = "ok"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


SourceStatusOrStr: TypeAlias = Annotated[SourceStatus | str, open_enum_validator(SourceStatus)]
