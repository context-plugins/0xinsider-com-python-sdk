from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel

GetPlatformsErrorBody: TypeAlias = ApiErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _GetPlatformsError:
    def map(self, status_code: int, content: bytes) -> GetPlatformsErrorBody:
        match status_code:
            case 408 | 429 | 500:
                return decode_json[ApiErrorModel](content)
            case _:
                return RawError(status_code, content)


get_platforms_error_mapper: Final[ErrorMapper[GetPlatformsErrorBody]] = _GetPlatformsError()
