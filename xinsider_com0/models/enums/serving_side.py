from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServingSide(str, Enum):
    """The serving player in live_score.scores display order. Omitted when API-Tennis does not identify the server."""

    FIRST = "first"
    SECOND = "second"

    __str__ = str.__str__


ServingSideOrStr: TypeAlias = Annotated[ServingSide | str, open_enum_validator(ServingSide)]
