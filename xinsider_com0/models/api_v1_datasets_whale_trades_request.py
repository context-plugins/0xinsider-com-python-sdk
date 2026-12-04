from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ApiV1DatasetsWhaleTradesRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    from_: RFC3339DateTime = Field(alias="from")
    to: RFC3339DateTime
    condition_id: Optional[str] = UNSET
    """Raw provider condition id or mkt_-prefixed id."""

    min_size: Optional[float] = UNSET
    """USD minimum, normalized to cents like replay."""


class ApiV1DatasetsWhaleTradesRequestDict(TypedDict):
    from_: RFC3339DateTime
    to: RFC3339DateTime
    condition_id: NotRequired[str]
    min_size: NotRequired[float]
