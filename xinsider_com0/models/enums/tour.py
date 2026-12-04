from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Tour(str, Enum):
    """Tennis tour this competitor belongs to. Present for every tennis entry whether or not ``headshot`` resolved, so a
    consumer can tell a tennis player with no photo from a non-tennis team. Absent for every other sport. Only ``atp``
    and ``wta`` name a gender; the ITF World Tennis Tour runs men's and women's events and the provider does not say
    which, so ``itf`` means tennis with gender unknown."""

    ATP = "atp"
    WTA = "wta"
    ITF = "itf"

    __str__ = str.__str__


TourOrStr: TypeAlias = Annotated[Tour | str, open_enum_validator(Tour)]
