from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown

MinSize: TypeAlias = Annotated[str | float | Unknown, Field(union_mode="left_to_right")]

MinSizeDict: TypeAlias = str | float
