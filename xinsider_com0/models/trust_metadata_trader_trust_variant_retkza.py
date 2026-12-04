from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .trust_completeness import TrustCompleteness, TrustCompletenessDict
from .trust_freshness import TrustFreshness, TrustFreshnessDict
from .trust_reconciliation import TrustReconciliation, TrustReconciliationDict
from .trust_source import TrustSource, TrustSourceDict


class TrustMetadataTraderTrustVariantRetkza(SdkBaseModel):
    """Computed, owned by trader_product_scope_records (markets) and dated by the record's computed_at, since 2026-10-27
    (#29830). For a wallet that traded no sports or esports market, which never gets a record, owned by traders
    (last_synced), the completed sync that found none, and dated by it, since 2026-10-29 (#30589, #30657; owned by
    traders (markets_traded) until #30657)."""

    source: TrustSource
    """Source metadata for a trust-critical value. Providers and DB/read models own business truth; clients should not
    infer missing provider facts from titles, slugs, zeros, or empty arrays."""

    freshness: TrustFreshness
    """Freshness metadata for a trust-critical value. This is separate from transport cache fields in ResponseMeta."""

    reconciliation: TrustReconciliation
    """How provider-owned facts were reconciled with stored/read-model values."""

    completeness: TrustCompleteness
    """Whether the described value or result set is complete for its stated contract."""


class TrustMetadataTraderTrustVariantRetkzaDict(TypedDict):
    source: TrustSourceDict
    freshness: TrustFreshnessDict
    reconciliation: TrustReconciliationDict
    completeness: TrustCompletenessDict
