from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RequiredTier(str, Enum):
    """The account or paid tier needed to open this unresolved rank."""

    ACCOUNT = "account"
    INSIDER = "insider"
    MAX = "max"

    __str__ = str.__str__


RequiredTierOrStr: TypeAlias = Annotated[RequiredTier | str, open_enum_validator(RequiredTier)]
