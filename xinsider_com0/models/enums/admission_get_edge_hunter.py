from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdmissionGetEdgeHunter(str, Enum):
    MOST_HELD_48H = "most_held_48h"

    __str__ = str.__str__


AdmissionGetEdgeHunterOrStr: TypeAlias = Annotated[
    AdmissionGetEdgeHunter | str, open_enum_validator(AdmissionGetEdgeHunter)
]
