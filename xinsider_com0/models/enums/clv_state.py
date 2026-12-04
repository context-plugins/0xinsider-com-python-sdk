from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClvState(str, Enum):
    """Aggregate CLV state. Counts remain available for mixed measured/pending/unavailable populations."""

    MEASURED = "measured"
    PENDING = "pending"
    UNAVAILABLE = "unavailable"
    NOT_APPLICABLE = "not_applicable"
    NONE = "none"

    __str__ = str.__str__


ClvStateOrStr: TypeAlias = Annotated[ClvState | str, open_enum_validator(ClvState)]
