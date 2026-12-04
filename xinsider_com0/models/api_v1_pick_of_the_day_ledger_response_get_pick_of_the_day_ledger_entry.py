from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .unions.pick_of_the_day_ledger_entry import PickOfTheDayLedgerEntry, PickOfTheDayLedgerEntryDict


class ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry(SdkBaseModel):
    object_: Literal["pick_of_the_day_ledger_entry"] = Field(default="pick_of_the_day_ledger_entry", alias="object")
    data: PickOfTheDayLedgerEntry
    """One ledger entry. Read ``state`` to know which shape you have; the three are disjoint."""

    meta: ResponseMeta


class ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntryDict(TypedDict):
    object_: Literal["pick_of_the_day_ledger_entry"]
    data: PickOfTheDayLedgerEntryDict
    meta: ResponseMetaDict
