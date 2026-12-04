from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceCoverage(str, Enum):
    PARTIAL_WHALE_THRESHOLD_FILLS = "partial_whale_threshold_fills"
    GRADED_WALLET_FILLS = "graded_wallet_fills"

    __str__ = str.__str__


SourceCoverageOrStr: TypeAlias = Annotated[SourceCoverage | str, open_enum_validator(SourceCoverage)]
