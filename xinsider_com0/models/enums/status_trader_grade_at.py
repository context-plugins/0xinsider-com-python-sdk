from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTraderGradeAt(str, Enum):
    """graded has a proven grade; ungraded is a proven null grade; unknown has no valid historical observation."""

    GRADED = "graded"
    UNGRADED = "ungraded"
    UNKNOWN = "unknown"

    __str__ = str.__str__


StatusTraderGradeAtOrStr: TypeAlias = Annotated[StatusTraderGradeAt | str, open_enum_validator(StatusTraderGradeAt)]
