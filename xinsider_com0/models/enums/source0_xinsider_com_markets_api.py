from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source0XinsiderComMarketsApi(str, Enum):
    """``cached``: the shared holder snapshot, at most 180 s old at compute time. ``live``: the provider answered a
    fresh complete walk for this compute."""

    CACHED = "cached"
    LIVE = "live"

    __str__ = str.__str__


Source0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Source0XinsiderComMarketsApi | str, open_enum_validator(Source0XinsiderComMarketsApi)
]
