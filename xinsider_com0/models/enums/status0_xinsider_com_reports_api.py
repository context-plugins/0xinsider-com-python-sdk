from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XinsiderComReportsApi(str, Enum):
    """complete only on a final body (snapshot.status final). partial for a live range and for a closed range whose body
    was read before final_after; reason says which. empty when the range has no whale activity."""

    COMPLETE = "complete"
    PARTIAL = "partial"
    EMPTY = "empty"

    __str__ = str.__str__


Status0XinsiderComReportsApiOrStr: TypeAlias = Annotated[
    Status0XinsiderComReportsApi | str, open_enum_validator(Status0XinsiderComReportsApi)
]
