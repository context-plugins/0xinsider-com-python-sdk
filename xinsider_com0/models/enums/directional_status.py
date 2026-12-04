from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DirectionalStatus(str, Enum):
    """Truthful state of the directional read, which classifies each graded holder by its fresh synced legs across the
    game's markets and, when holder_scan_complete is true, by Polymarket's currentValue on both outcomes of this market.
    A wider_holder row can remain emitted with unavailable and terminal wider_holder_emitted; in_play fails closed
    instead and terminates as in_play_directional_unavailable."""

    AVAILABLE = "available"
    UNKNOWN_UNGROUPED = "unknown_ungrouped"
    UNKNOWN_STALE = "unknown_stale"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


DirectionalStatusOrStr: TypeAlias = Annotated[DirectionalStatus | str, open_enum_validator(DirectionalStatus)]
