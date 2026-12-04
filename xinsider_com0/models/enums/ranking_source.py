from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RankingSource(str, Enum):
    """Ranking evidence provenance for Edge Hunter signals collections. The default board carries this clock/provenance
    in data.ranking_source and omits this optional meta field."""

    LIVE = "live"
    DB_ONLY = "db_only"

    __str__ = str.__str__


RankingSourceOrStr: TypeAlias = Annotated[RankingSource | str, open_enum_validator(RankingSource)]
