from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LargePositionsUpdatedData(SdkBaseModel):
    """``large_positions_updated`` data: one large-positions refresh finished."""

    count: int
    """Positions the refresh published."""


class LargePositionsUpdatedDataDict(TypedDict):
    count: int
