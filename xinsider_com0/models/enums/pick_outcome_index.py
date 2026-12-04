from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PickOutcomeIndex(int, Enum):
    """Index of the backed outcome within the market."""

    VALUE_0 = 0
    VALUE_1 = 1

    __str__ = str.__str__


PickOutcomeIndexOrInt: TypeAlias = Annotated[PickOutcomeIndex | int, open_enum_validator(PickOutcomeIndex)]
