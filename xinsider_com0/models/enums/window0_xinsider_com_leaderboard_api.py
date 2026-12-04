from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Window0XinsiderComLeaderboardApi(str, Enum):
    _7D = "7d"
    _30D = "30d"

    __str__ = str.__str__


Window0XinsiderComLeaderboardApiOrStr: TypeAlias = Annotated[
    Window0XinsiderComLeaderboardApi | str, open_enum_validator(Window0XinsiderComLeaderboardApi)
]
