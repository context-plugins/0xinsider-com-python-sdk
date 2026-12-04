from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Direction0XinsiderComWebhooksApi(str, Enum):
    """``upgrade`` when ``new_grade`` is better than ``old_grade``, else ``downgrade``."""

    UPGRADE = "upgrade"
    DOWNGRADE = "downgrade"

    __str__ = str.__str__


Direction0XinsiderComWebhooksApiOrStr: TypeAlias = Annotated[
    Direction0XinsiderComWebhooksApi | str, open_enum_validator(Direction0XinsiderComWebhooksApi)
]
