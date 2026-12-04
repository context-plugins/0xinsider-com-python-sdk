from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .counterparty_execution import CounterpartyExecution, CounterpartyExecutionDict
from .enums.status_counterparty_analysis import StatusCounterpartyAnalysisOrStr


class CounterpartyAnalysis(SdkBaseModel):
    status: StatusCounterpartyAnalysisOrStr
    unavailable_reason: Optional[str] = UNSET
    snapshot_id: Optional[str] = UNSET
    """Deterministic immutable membership snapshot for this detail response."""

    analysis_id: Optional[str] = UNSET
    """Stable digest binding page cursors to one snapshot and execution set."""

    execution_count: int
    available_execution_count: int
    unavailable_execution_count: int
    executions: list[CounterpartyExecution]
    executions_next_cursor: Optional[str] = UNSET
    """Stable cursor after the last execution included in the bounded inline page."""


class CounterpartyAnalysisDict(TypedDict):
    status: StatusCounterpartyAnalysisOrStr
    unavailable_reason: NotRequired[str]
    snapshot_id: NotRequired[str]
    analysis_id: NotRequired[str]
    execution_count: int
    available_execution_count: int
    unavailable_execution_count: int
    executions: list[CounterpartyExecutionDict]
    executions_next_cursor: NotRequired[str]
