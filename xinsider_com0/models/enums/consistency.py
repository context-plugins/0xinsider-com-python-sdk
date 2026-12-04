from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Consistency(str, Enum):
    LIVE = "live"
    SNAPSHOT = "snapshot"

    __str__ = str.__str__


ConsistencyOrStr: TypeAlias = Annotated[Consistency | str, open_enum_validator(Consistency)]
