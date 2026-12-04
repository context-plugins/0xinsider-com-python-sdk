from __future__ import annotations

from typing import Annotated, Any, TypeAlias

from pydantic import Field

from ...core import Unknown

Data0XinsiderComMcpApi: TypeAlias = Annotated[
    dict[str, Any] | str | float | bool | Unknown, Field(union_mode="left_to_right")
]
"""Optional JSON-serializable error data."""

Data0XinsiderComMcpApiDict: TypeAlias = dict[str, Any] | str | float | bool
