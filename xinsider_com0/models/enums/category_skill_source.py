from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategorySkillSource(str, Enum):
    """Whole filtered snapshot category-evidence status before pagination. Operational live always remains partial
    source coverage."""

    LIVE = "live"
    PARTIAL = "partial"
    DEGRADED = "degraded"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


CategorySkillSourceOrStr: TypeAlias = Annotated[CategorySkillSource | str, open_enum_validator(CategorySkillSource)]
