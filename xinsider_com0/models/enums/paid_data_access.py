from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaidDataAccess(str, Enum):
    ACTIVE = "active"
    LAPSED = "lapsed"

    __str__ = str.__str__


PaidDataAccessOrStr: TypeAlias = Annotated[PaidDataAccess | str, open_enum_validator(PaidDataAccess)]
