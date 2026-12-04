from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SideMarketHolder(str, Enum):
    """The outcome this wallet nets to. A wallet holding both outcomes is listed once, on its net side; see
    ``other_outcome_shares``."""

    YES = "YES"
    NO = "NO"

    __str__ = str.__str__


SideMarketHolderOrStr: TypeAlias = Annotated[SideMarketHolder | str, open_enum_validator(SideMarketHolder)]
