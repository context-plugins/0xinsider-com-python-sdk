from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .combo_live_count import ComboLiveCount, ComboLiveCountDict


class CombosSummary(SdkBaseModel):
    """Stored live combo count. Null means the first count is unavailable, never zero."""

    live: ComboLiveCount


class CombosSummaryDict(TypedDict):
    live: ComboLiveCountDict
