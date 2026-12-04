from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.kind0_xinsider_com_reports_api import Kind0XinsiderComReportsApiOrStr
from .report_payload import ReportPayload, ReportPayloadDict
from .report_reconciliation import ReportReconciliation, ReportReconciliationDict
from .report_source_range import ReportSourceRange, ReportSourceRangeDict
from .snapshot_completeness import SnapshotCompleteness, SnapshotCompletenessDict
from .snapshot_state import SnapshotState, SnapshotStateDict


class ReportSnapshot(SdkBaseModel):
    kind: Kind0XinsiderComReportsApiOrStr
    generated_at: RFC3339DateTime
    source_range: ReportSourceRange
    snapshot: SnapshotState
    completeness: SnapshotCompleteness
    reconciliation: ReportReconciliation
    report: ReportPayload


class ReportSnapshotDict(TypedDict):
    kind: Kind0XinsiderComReportsApiOrStr
    generated_at: RFC3339DateTime
    source_range: ReportSourceRangeDict
    snapshot: SnapshotStateDict
    completeness: SnapshotCompletenessDict
    reconciliation: ReportReconciliationDict
    report: ReportPayloadDict
