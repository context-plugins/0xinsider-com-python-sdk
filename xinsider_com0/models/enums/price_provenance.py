from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PriceProvenance(str, Enum):
    """Which provider price observation supplies this leg."""

    GAMMA_OUTCOME_PRICES = "gamma_outcome_prices"
    CLOB_DISPLAY = "clob_display"

    __str__ = str.__str__


PriceProvenanceOrStr: TypeAlias = Annotated[PriceProvenance | str, open_enum_validator(PriceProvenance)]
