from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReportReconciliation(SdkBaseModel):
    volume_kind: Literal["local_whale_activity_volume"] = "local_whale_activity_volume"
    whale_volume_source: str
    """Where the whale volume in this report is read from: the column name ``whale_alerts.usdc_notional_num``, followed
    in parentheses by the reconciliation note the server attaches to it. The server has always sent the note with the
    name, so this is not a bare constant; match on the prefix, not the whole string."""

    notes: str


class ReportReconciliationDict(TypedDict):
    volume_kind: Literal["local_whale_activity_volume"]
    whale_volume_source: str
    notes: str
