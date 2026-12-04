from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XinsiderComSystemApi(str, Enum):
    OK = "ok"
    DEGRADED = "degraded"
    DOWN = "down"
    MAINTENANCE = "maintenance"

    __str__ = str.__str__


Status0XinsiderComSystemApiOrStr: TypeAlias = Annotated[
    Status0XinsiderComSystemApi | str, open_enum_validator(Status0XinsiderComSystemApi)
]
