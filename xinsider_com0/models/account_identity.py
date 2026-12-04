from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data import Data, DataDict
from .response_meta import ResponseMeta, ResponseMetaDict


class AccountIdentity(SdkBaseModel):
    object_: Literal["account"] = Field(default="account", alias="object")
    data: Data
    meta: ResponseMeta


class AccountIdentityDict(TypedDict):
    object_: Literal["account"]
    data: DataDict
    meta: ResponseMetaDict
