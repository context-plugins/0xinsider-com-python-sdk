from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_whale_dataset_job import DataWhaleDatasetJob, DataWhaleDatasetJobDict
from .response_meta import ResponseMeta, ResponseMetaDict


class WhaleDatasetJob(SdkBaseModel):
    object_: Literal["whale_dataset_job"] = Field(default="whale_dataset_job", alias="object")
    data: DataWhaleDatasetJob
    meta: ResponseMeta


class WhaleDatasetJobDict(TypedDict):
    object_: Literal["whale_dataset_job"]
    data: DataWhaleDatasetJobDict
    meta: ResponseMetaDict
