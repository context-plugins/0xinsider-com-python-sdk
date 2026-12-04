from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pick_of_the_day_ledger import PickOfTheDayLedger, PickOfTheDayLedgerDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1PickOfTheDayLedgerResponse(SdkBaseModel):
    object_: Literal["pick_of_the_day_ledger"] = Field(default="pick_of_the_day_ledger", alias="object")
    data: PickOfTheDayLedger
    """The commitment ledger: every published pick, ascending, in the state its commitment is actually in. The counts
    are derived from entries in the same pass that builds it."""

    meta: ResponseMeta


class ApiV1PickOfTheDayLedgerResponseDict(TypedDict):
    object_: Literal["pick_of_the_day_ledger"]
    data: PickOfTheDayLedgerDict
    meta: ResponseMetaDict
