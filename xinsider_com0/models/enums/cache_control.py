from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CacheControl(str, Enum):
    PRIVATE_NO_CACHE = "private, no-cache"

    __str__ = str.__str__


CacheControlOrStr: TypeAlias = Annotated[CacheControl | str, open_enum_validator(CacheControl)]
