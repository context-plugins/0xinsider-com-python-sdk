from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCounterpartyAnalysis(str, Enum):
    AVAILABLE = "available"
    PARTIAL = "partial"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


StatusCounterpartyAnalysisOrStr: TypeAlias = Annotated[
    StatusCounterpartyAnalysis | str, open_enum_validator(StatusCounterpartyAnalysis)
]
