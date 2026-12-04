from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XinsiderComMarketsApi(str, Enum):
    COMPLETE = "complete"
    PARTIAL = "partial"
    NOT_COMPUTED = "not_computed"
    NOT_APPLICABLE = "not_applicable"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


Status0XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Status0XinsiderComMarketsApi | str, open_enum_validator(Status0XinsiderComMarketsApi)
]
