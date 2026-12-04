from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ComboLiveCount(SdkBaseModel):
    count: int
    """Traded combos whose YES conjunction remains pending."""

    computed_at: RFC3339DateTime
    """Time the count was computed; check its age before using it."""


class ComboLiveCountDict(TypedDict):
    count: int
    computed_at: RFC3339DateTime
