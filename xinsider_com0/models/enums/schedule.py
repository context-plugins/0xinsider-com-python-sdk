from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Schedule(str, Enum):
    """available when the provider supplied a kickoff."""

    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


ScheduleOrStr: TypeAlias = Annotated[Schedule | str, open_enum_validator(Schedule)]
