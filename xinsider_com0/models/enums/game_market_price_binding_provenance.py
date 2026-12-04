from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GameMarketPriceBindingProvenance(str, Enum):
    """How the existing sports-board writer bound prices to competitors."""

    PROVIDER_IDS = "provider_ids"
    EXACT_LABELS = "exact_labels"
    CONTAINMENT_LABELS = "containment_labels"
    ELIMINATION = "elimination"

    __str__ = str.__str__


GameMarketPriceBindingProvenanceOrStr: TypeAlias = Annotated[
    GameMarketPriceBindingProvenance | str, open_enum_validator(GameMarketPriceBindingProvenance)
]
