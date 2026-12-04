from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KindSports(str, Enum):
    SPORTS = "sports"
    ESPORTS = "esports"

    __str__ = str.__str__


KindSportsOrStr: TypeAlias = Annotated[KindSports | str, open_enum_validator(KindSports)]
