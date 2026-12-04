from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .trust_metadata import TrustMetadata, TrustMetadataDict


class MarketSnapshotTrustMarketSnapshot(SdkBaseModel):
    """Price and spread trust metadata. Present only when expand=trust or expand[]=trust is requested."""

    current_price: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    spread_bps: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""


class MarketSnapshotTrustMarketSnapshotDict(TypedDict):
    current_price: TrustMetadataDict
    spread_bps: TrustMetadataDict
