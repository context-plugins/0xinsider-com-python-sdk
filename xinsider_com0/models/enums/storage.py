from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Storage(str, Enum):
    """durable for canonical daily, ISO-week, and monthly snapshot identities; ephemeral for explicit weekly from/to
    ranges, which are recomputed within a bounded 31-day window and never persisted."""

    DURABLE = "durable"
    EPHEMERAL = "ephemeral"

    __str__ = str.__str__


StorageOrStr: TypeAlias = Annotated[Storage | str, open_enum_validator(Storage)]
