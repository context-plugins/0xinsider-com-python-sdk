from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error0_xinsider_com_mcp_api import ApiError0XinsiderComMcpApi
from ..models.mcp_json_rpc_error import McpJsonRpcError

CreateMcpJsonRpcResponseErrorBody: TypeAlias = McpJsonRpcError | ApiError0XinsiderComMcpApi | RawError


@dataclass(frozen=True, slots=True)
class _CreateMcpJsonRpcResponseError:
    def map(self, status_code: int, content: bytes) -> CreateMcpJsonRpcResponseErrorBody:
        match status_code:
            case 400:
                return decode_json[McpJsonRpcError](content)
            case 401 | 402 | 403 | 429 | 500:
                return decode_json[ApiError0XinsiderComMcpApi](content)
            case _:
                return RawError(status_code, content)


create_mcp_json_rpc_response_error_mapper: Final[
    ErrorMapper[CreateMcpJsonRpcResponseErrorBody]
] = _CreateMcpJsonRpcResponseError()
