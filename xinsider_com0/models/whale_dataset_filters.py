from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class WhaleDatasetFilters(SdkBaseModel):
    """Normalized immutable request; [from, to), maximum 31 days; min_size rounded to cents like durable replay."""

    from_: RFC3339DateTime = Field(alias="from")
    to: RFC3339DateTime
    condition_id: str | None
    min_size_cents: int | None


class WhaleDatasetFiltersDict(TypedDict):
    from_: RFC3339DateTime
    to: RFC3339DateTime
    condition_id: str | None
    min_size_cents: int | None
