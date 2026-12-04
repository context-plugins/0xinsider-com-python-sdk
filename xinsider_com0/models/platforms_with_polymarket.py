from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .platform_capabilities import PlatformCapabilities, PlatformCapabilitiesDict


class PlatformsWithPolymarket(SdkBaseModel):
    polymarket: PlatformCapabilities


class PlatformsWithPolymarketDict(TypedDict):
    polymarket: PlatformCapabilitiesDict
