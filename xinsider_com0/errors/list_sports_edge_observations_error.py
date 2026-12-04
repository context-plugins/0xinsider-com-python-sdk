from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel

ListSportsEdgeObservationsErrorBody: TypeAlias = ApiErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _ListSportsEdgeObservationsError:
    def map(self, status_code: int, content: bytes) -> ListSportsEdgeObservationsErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403 | 408 | 410 | 423 | 429 | 500 | 503:
                return decode_json[ApiErrorModel](content)
            case _:
                return RawError(status_code, content)


list_sports_edge_observations_error_mapper: Final[
    ErrorMapper[ListSportsEdgeObservationsErrorBody]
] = _ListSportsEdgeObservationsError()
