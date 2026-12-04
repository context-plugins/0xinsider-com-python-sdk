from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Coverage(str, Enum):
    """Sections represented by the artifact. JSON and NDJSON carry the full envelope and trades; CSV carries trade rows
    only."""

    FULL_ENVELOPE_AND_TRADES = "full_envelope_and_trades"
    TRADES_ONLY = "trades_only"

    __str__ = str.__str__


CoverageOrStr: TypeAlias = Annotated[Coverage | str, open_enum_validator(Coverage)]
