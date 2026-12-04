from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

IdApiV1McpRequest: TypeAlias = Annotated[str | float | Unknown, Field(union_mode="left_to_right")]
"""Request identifier echoed exactly in one JSON-RPC response; supported notifications omit it and receive an empty HTTP
202."""

IdApiV1McpRequestDict: TypeAlias = str | float
