from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel

BatchGetTradersErrorBody: TypeAlias = ApiErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _BatchGetTradersError:
    def map(self, status_code: int, content: bytes) -> BatchGetTradersErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403 | 408 | 413 | 415 | 423 | 429 | 500 | 503:
                return decode_json[ApiErrorModel](content)
            case _:
                return RawError(status_code, content)


batch_get_traders_error_mapper: Final[ErrorMapper[BatchGetTradersErrorBody]] = _BatchGetTradersError()
