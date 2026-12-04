from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategorySkillScope(str, Enum):
    OBSERVED_GOLDSKY_PRIMARY_TAKER_FILL = "observed_goldsky_primary_taker_fill"

    __str__ = str.__str__


CategorySkillScopeOrStr: TypeAlias = Annotated[CategorySkillScope | str, open_enum_validator(CategorySkillScope)]
