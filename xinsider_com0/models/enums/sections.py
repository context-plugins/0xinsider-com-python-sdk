from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sections(str, Enum):
    ENTRIES = "entries"
    STATS = "stats"
    MONTHLY = "monthly"
    YEAR_TOTALS = "year_totals"
    DRAWDOWN = "drawdown"

    __str__ = str.__str__


SectionsOrStr: TypeAlias = Annotated[Sections | str, open_enum_validator(Sections)]
