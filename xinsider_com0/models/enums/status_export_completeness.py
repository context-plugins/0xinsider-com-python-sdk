from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusExportCompleteness(str, Enum):
    COMPLETE = "complete"
    PARTIAL = "partial"
    EMPTY = "empty"

    __str__ = str.__str__


StatusExportCompletenessOrStr: TypeAlias = Annotated[
    StatusExportCompleteness | str, open_enum_validator(StatusExportCompleteness)
]
