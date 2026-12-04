from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DominantSide(str, Enum):
    """``yes`` when ``net_flow_usd`` is 0 or more, else ``no``."""

    YES = "yes"
    NO = "no"

    __str__ = str.__str__


DominantSideOrStr: TypeAlias = Annotated[DominantSide | str, open_enum_validator(DominantSide)]
