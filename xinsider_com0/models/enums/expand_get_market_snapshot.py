from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpandGetMarketSnapshot(str, Enum):
    TRUST = "trust"

    __str__ = str.__str__


ExpandGetMarketSnapshotOrStr: TypeAlias = Annotated[
    ExpandGetMarketSnapshot | str, open_enum_validator(ExpandGetMarketSnapshot)
]
