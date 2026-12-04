from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Platform0XinsiderComPickOfTheDayApi(str, Enum):
    """Provider platform. Always polymarket."""

    POLYMARKET = "polymarket"

    __str__ = str.__str__


Platform0XinsiderComPickOfTheDayApiOrStr: TypeAlias = Annotated[
    Platform0XinsiderComPickOfTheDayApi | str, open_enum_validator(Platform0XinsiderComPickOfTheDayApi)
]
