from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel

ActivateWebhookSecretErrorBody: TypeAlias = ApiErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _ActivateWebhookSecretError:
    def map(self, status_code: int, content: bytes) -> ActivateWebhookSecretErrorBody:
        match status_code:
            case 400 | 401 | 402 | 403 | 404 | 408 | 409 | 422 | 423 | 429 | 500 | 503:
                return decode_json[ApiErrorModel](content)
            case _:
                return RawError(status_code, content)


activate_webhook_secret_error_mapper: Final[ErrorMapper[ActivateWebhookSecretErrorBody]] = _ActivateWebhookSecretError()
