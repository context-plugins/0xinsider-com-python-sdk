from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XUsageAccounting(str, Enum):
    PERSISTED = "persisted"
    FAILED = "failed"
    UNKNOWN = "unknown"

    __str__ = str.__str__


XUsageAccountingOrStr: TypeAlias = Annotated[XUsageAccounting | str, open_enum_validator(XUsageAccounting)]
