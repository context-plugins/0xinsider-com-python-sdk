from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class McpProtocolVersion(str, Enum):
    _2025_11_25 = "2025-11-25"
    _2025_06_18 = "2025-06-18"
    _2025_03_26 = "2025-03-26"
    _2024_11_05 = "2024-11-05"

    __str__ = str.__str__


McpProtocolVersionOrStr: TypeAlias = Annotated[McpProtocolVersion | str, open_enum_validator(McpProtocolVersion)]
