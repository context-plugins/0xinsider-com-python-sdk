from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LockedPick(SdkBaseModel):
    pick_rank: int
    required_tier: Literal["max"] = "max"


class LockedPickDict(TypedDict):
    pick_rank: int
    required_tier: Literal["max"]
