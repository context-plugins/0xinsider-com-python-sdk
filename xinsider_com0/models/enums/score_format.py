from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScoreFormat(str, Enum):
    """Shape the provider score string was parsed into. ``two_side`` is one aggregate per side (basketball ``105-98``),
    ``multi_set`` is per-set columns (tennis ``6-7(5-7), 6-0, 1-0``), ``esports_series`` is a maps/sets/format triplet
    (``000-000|2-0|Bo3``). Omitted when the score could not be parsed."""

    TWO_SIDE = "two_side"
    MULTI_SET = "multi_set"
    ESPORTS_SERIES = "esports_series"

    __str__ = str.__str__


ScoreFormatOrStr: TypeAlias = Annotated[ScoreFormat | str, open_enum_validator(ScoreFormat)]
