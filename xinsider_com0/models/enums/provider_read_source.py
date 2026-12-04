from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProviderReadSource(str, Enum):
    """Whether the provider holder page came from the shared cache or a live provider read."""

    CACHED = "cached"
    LIVE = "live"

    __str__ = str.__str__


ProviderReadSourceOrStr: TypeAlias = Annotated[ProviderReadSource | str, open_enum_validator(ProviderReadSource)]
