from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel

GetEventReplaySinceErrorBody: TypeAlias = ApiErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _GetEventReplaySinceError:
    def map(self, status_code: int, content: bytes) -> GetEventReplaySinceErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403 | 408 | 423 | 429 | 500 | 503:
                return decode_json[ApiErrorModel](content)
            case _:
                return RawError(status_code, content)


get_event_replay_since_error_mapper: Final[ErrorMapper[GetEventReplaySinceErrorBody]] = _GetEventReplaySinceError()
