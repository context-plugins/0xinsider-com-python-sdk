from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel

GetApiDiscoveryErrorBody: TypeAlias = ApiErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _GetApiDiscoveryError:
    def map(self, status_code: int, content: bytes) -> GetApiDiscoveryErrorBody:
        match status_code:
            case 408 | 429 | 500:
                return decode_json[ApiErrorModel](content)
            case _:
                return RawError(status_code, content)


get_api_discovery_error_mapper: Final[ErrorMapper[GetApiDiscoveryErrorBody]] = _GetApiDiscoveryError()
