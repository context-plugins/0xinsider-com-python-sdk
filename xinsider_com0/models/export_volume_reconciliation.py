from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExportVolumeReconciliation(SdkBaseModel):
    provider_lifetime_volume: float | None
    """Deprecated (#30499): always null since 2026-10-29. It held Polymarket's volume across every market of the wallet,
    which reconciles nothing against the sports and esports exported_activity_volume; the key stays so existing V1
    clients keep parsing. Read exported_activity_volume for the wallet's sports and esports volume."""

    exported_activity_volume: float | None
    """Volume in USD, buys and sells, in sports and esports markets, each fill's size times its price with fees
    excluded, summed over the wallet's stored daily volume rows (from the fills 0xinsider stores for the wallet): the
    export file's summary.volume_reconciliation.exported_activity_volume, not the sum of its pnl[].total_volume, which
    is null on a day the trade rollups do not cover. Never Polymarket's share count. Null when any of those rows has no
    volume: a sum over the other days would be a partial subtotal."""

    exported_market_cost_basis: float
    """Cost basis in USD summed over the wallet's sports and esports markets, the markets section of the export."""

    provider_activity_volume_gap: float | None
    """Always null. provider_lifetime_volume covered every market and exported_activity_volume sports and esports
    markets only, so their difference measured nothing; the field stays so existing clients keep parsing the object."""

    activity_volume_coverage: float | None
    """Always null, for the same reason as provider_activity_volume_gap."""


class ExportVolumeReconciliationDict(TypedDict):
    provider_lifetime_volume: float | None
    exported_activity_volume: float | None
    exported_market_cost_basis: float
    provider_activity_volume_gap: float | None
    activity_volume_coverage: float | None
