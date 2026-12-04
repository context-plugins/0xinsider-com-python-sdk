from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DirectionalSource(str, Enum):
    """Directional evidence provenance for Edge Hunter signals collections. The default board carries this provenance in
    data.directional_source and omits this optional meta field."""

    LIVE = "live"
    DEGRADED = "degraded"

    __str__ = str.__str__


DirectionalSourceOrStr: TypeAlias = Annotated[DirectionalSource | str, open_enum_validator(DirectionalSource)]
