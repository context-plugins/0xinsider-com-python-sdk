from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutcomeGetMarketHolders(str, Enum):
    YES = "yes"
    NO = "no"
    ALL = "all"

    __str__ = str.__str__


OutcomeGetMarketHoldersOrStr: TypeAlias = Annotated[
    OutcomeGetMarketHolders | str, open_enum_validator(OutcomeGetMarketHolders)
]
