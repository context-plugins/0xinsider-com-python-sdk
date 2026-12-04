from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.enrichment_status import EnrichmentStatusOrStr
from .enums.price_status import PriceStatusOrStr


class Freshness(SdkBaseModel):
    enrichment_status: EnrichmentStatusOrStr
    price_status: PriceStatusOrStr


class FreshnessDict(TypedDict):
    enrichment_status: EnrichmentStatusOrStr
    price_status: PriceStatusOrStr
