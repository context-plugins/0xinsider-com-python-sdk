from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchType(str, Enum):
    COMPLEMENTARY = "COMPLEMENTARY"
    MINT = "MINT"
    MERGE = "MERGE"

    __str__ = str.__str__


MatchTypeOrStr: TypeAlias = Annotated[MatchType | str, open_enum_validator(MatchType)]
