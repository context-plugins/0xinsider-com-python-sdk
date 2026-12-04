from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .wallet_grade_changed_data import WalletGradeChangedData, WalletGradeChangedDataDict


class WalletGradeChangedRequest(SdkBaseModel):
    id: str
    """Stable event id, identical across retries of the same logical event."""

    type_: Literal["wallet_grade_changed"] = Field(default="wallet_grade_changed", alias="type")
    created_at: RFC3339DateTime
    """When the producer recorded the event; for a trade event, the fill time. Retries resend the same body, so it is
    not the time of the attempt."""

    data: WalletGradeChangedData
    """``wallet_grade_changed`` data (Pro and Max): a tracked wallet's grade moved on a re-grade."""


class WalletGradeChangedRequestDict(TypedDict):
    id: str
    type_: Literal["wallet_grade_changed"]
    created_at: RFC3339DateTime
    data: WalletGradeChangedDataDict
