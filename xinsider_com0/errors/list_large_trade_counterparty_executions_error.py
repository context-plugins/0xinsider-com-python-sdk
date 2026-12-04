from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel

ListLargeTradeCounterpartyExecutionsErrorBody: TypeAlias = ApiErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _ListLargeTradeCounterpartyExecutionsError:
    def map(self, status_code: int, content: bytes) -> ListLargeTradeCounterpartyExecutionsErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403 | 404 | 429 | 500 | 503:
                return decode_json[ApiErrorModel](content)
            case _:
                return RawError(status_code, content)


list_large_trade_counterparty_executions_error_mapper: Final[
    ErrorMapper[ListLargeTradeCounterpartyExecutionsErrorBody]
] = _ListLargeTradeCounterpartyExecutionsError()
