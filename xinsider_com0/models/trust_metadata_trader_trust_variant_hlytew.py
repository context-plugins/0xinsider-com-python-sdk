from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .trust_completeness import TrustCompleteness, TrustCompletenessDict
from .trust_freshness import TrustFreshness, TrustFreshnessDict
from .trust_reconciliation import TrustReconciliation, TrustReconciliationDict
from .trust_source import TrustSource, TrustSourceDict


class TrustMetadataTraderTrustVariantHlytew(SdkBaseModel):
    """Computed, owned by trader_product_scope_records (win_rate) and dated by the record's computed_at, since
    2026-10-27 (#29830)."""

    source: TrustSource
    """Source metadata for a trust-critical value. Providers and DB/read models own business truth; clients should not
    infer missing provider facts from titles, slugs, zeros, or empty arrays."""

    freshness: TrustFreshness
    """Freshness metadata for a trust-critical value. This is separate from transport cache fields in ResponseMeta."""

    reconciliation: TrustReconciliation
    """How provider-owned facts were reconciled with stored/read-model values."""

    completeness: TrustCompleteness
    """Whether the described value or result set is complete for its stated contract."""


class TrustMetadataTraderTrustVariantHlytewDict(TypedDict):
    source: TrustSourceDict
    freshness: TrustFreshnessDict
    reconciliation: TrustReconciliationDict
    completeness: TrustCompletenessDict
