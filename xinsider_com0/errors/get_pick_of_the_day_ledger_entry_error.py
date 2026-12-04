from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel

GetPickOfTheDayLedgerEntryErrorBody: TypeAlias = ApiErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _GetPickOfTheDayLedgerEntryError:
    def map(self, status_code: int, content: bytes) -> GetPickOfTheDayLedgerEntryErrorBody:
        match status_code:
            case 400 | 404 | 408 | 429 | 500 | 503:
                return decode_json[ApiErrorModel](content)
            case _:
                return RawError(status_code, content)


get_pick_of_the_day_ledger_entry_error_mapper: Final[
    ErrorMapper[GetPickOfTheDayLedgerEntryErrorBody]
] = _GetPickOfTheDayLedgerEntryError()
