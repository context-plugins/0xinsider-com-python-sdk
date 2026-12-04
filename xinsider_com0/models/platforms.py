from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .platforms_with_polymarket import PlatformsWithPolymarket, PlatformsWithPolymarketDict


class Platforms(SdkBaseModel):
    platforms: PlatformsWithPolymarket


class PlatformsDict(TypedDict):
    platforms: PlatformsWithPolymarketDict
