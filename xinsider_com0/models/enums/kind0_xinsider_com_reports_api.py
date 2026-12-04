from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind0XinsiderComReportsApi(str, Enum):
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"

    __str__ = str.__str__


Kind0XinsiderComReportsApiOrStr: TypeAlias = Annotated[
    Kind0XinsiderComReportsApi | str, open_enum_validator(Kind0XinsiderComReportsApi)
]
