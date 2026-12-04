from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CohortGetEdgeHunter(str, Enum):
    WIDER_HOLDER = "wider_holder"
    IN_PLAY = "in_play"
    EMERGING_PILE = "emerging_pile"

    __str__ = str.__str__


CohortGetEdgeHunterOrStr: TypeAlias = Annotated[CohortGetEdgeHunter | str, open_enum_validator(CohortGetEdgeHunter)]
