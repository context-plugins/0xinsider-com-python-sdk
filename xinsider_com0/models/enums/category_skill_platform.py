from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategorySkillPlatform(str, Enum):
    POLYMARKET = "polymarket"

    __str__ = str.__str__


CategorySkillPlatformOrStr: TypeAlias = Annotated[
    CategorySkillPlatform | str, open_enum_validator(CategorySkillPlatform)
]
