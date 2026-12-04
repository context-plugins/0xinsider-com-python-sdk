from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel

GetPickOfTheDayArchiveErrorBody: TypeAlias = ApiErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _GetPickOfTheDayArchiveError:
    def map(self, status_code: int, content: bytes) -> GetPickOfTheDayArchiveErrorBody:
        match status_code:
            case 401 | 402 | 403 | 408 | 423 | 429 | 500 | 503:
                return decode_json[ApiErrorModel](content)
            case _:
                return RawError(status_code, content)


get_pick_of_the_day_archive_error_mapper: Final[
    ErrorMapper[GetPickOfTheDayArchiveErrorBody]
] = _GetPickOfTheDayArchiveError()
