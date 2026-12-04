from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutcomeSide(str, Enum):
    YES = "yes"
    NO = "no"

    __str__ = str.__str__


OutcomeSideOrStr: TypeAlias = Annotated[OutcomeSide | str, open_enum_validator(OutcomeSide)]
