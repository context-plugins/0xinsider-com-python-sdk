from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Cohort(str, Enum):
    """Source cohort or additive projection view. emerging_pile is projected from wider_holder after source computation,
    overlaps its funnel denominator, and uses the source row's directional evidence."""

    WIDER_HOLDER = "wider_holder"
    IN_PLAY = "in_play"
    EMERGING_PILE = "emerging_pile"

    __str__ = str.__str__


CohortOrStr: TypeAlias = Annotated[Cohort | str, open_enum_validator(Cohort)]
