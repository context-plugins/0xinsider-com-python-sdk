from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ObservationSource(str, Enum):
    """The clock used for observed_at. board_snapshot is this service’s cache observation, not a provider source
    timestamp."""

    BOARD_SNAPSHOT = "board_snapshot"
    CLOB_DISPLAY = "clob_display"

    __str__ = str.__str__


ObservationSourceOrStr: TypeAlias = Annotated[ObservationSource | str, open_enum_validator(ObservationSource)]
