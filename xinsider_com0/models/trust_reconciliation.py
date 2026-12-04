from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_trust_reconciliation import StatusTrustReconciliationOrStr


class TrustReconciliation(SdkBaseModel):
    """How provider-owned facts were reconciled with stored/read-model values."""

    status: StatusTrustReconciliationOrStr
    detail: Optional[str] = UNSET


class TrustReconciliationDict(TypedDict):
    status: StatusTrustReconciliationOrStr
    detail: NotRequired[str]
