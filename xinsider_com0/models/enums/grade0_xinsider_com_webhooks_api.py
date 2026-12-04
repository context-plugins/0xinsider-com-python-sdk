from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Grade0XinsiderComWebhooksApi(str, Enum):
    """The wallet's grade when the event was published; ``null`` when it has none."""

    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


Grade0XinsiderComWebhooksApiOrStr: TypeAlias = Annotated[
    Grade0XinsiderComWebhooksApi | str, open_enum_validator(Grade0XinsiderComWebhooksApi)
]
