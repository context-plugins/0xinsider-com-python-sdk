from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Competitors(str, Enum):
    """provider_ids when every side carries a provider id, labels when only the provider's names identify them,
    unavailable when neither exists. Do not join on names when this reads labels."""

    PROVIDER_IDS = "provider_ids"
    LABELS = "labels"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


CompetitorsOrStr: TypeAlias = Annotated[Competitors | str, open_enum_validator(Competitors)]
