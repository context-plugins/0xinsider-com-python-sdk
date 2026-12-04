from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdmittedByEdgeHunterObservationDeparture(str, Enum):
    """The departed card's admitted_by: most_held_48h on an admission=most_held_48h response."""

    MOST_HELD = "most_held"
    SOONEST_KICKOFF = "soonest_kickoff"
    MOST_HELD_48H = "most_held_48h"

    __str__ = str.__str__


AdmittedByEdgeHunterObservationDepartureOrStr: TypeAlias = Annotated[
    AdmittedByEdgeHunterObservationDeparture | str, open_enum_validator(AdmittedByEdgeHunterObservationDeparture)
]
