from __future__ import annotations

from typing import Any, Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.method import MethodOrStr
from .unions.id_api_v1_mcp_request import IdApiV1McpRequest, IdApiV1McpRequestDict


class ApiV1McpRequest(SdkBaseModel):
    jsonrpc: Literal["2.0"] = "2.0"
    """JSON-RPC protocol version; this server accepts 2.0."""

    id: OptionalNullable[IdApiV1McpRequest] = UNSET
    """Request identifier echoed exactly in one JSON-RPC response; supported notifications omit it and receive an empty
    HTTP 202."""

    method: MethodOrStr
    """MCP method to invoke."""

    params: Optional[dict[str, Any]] = UNSET
    """Method-specific MCP parameters."""


class ApiV1McpRequestDict(TypedDict):
    jsonrpc: Literal["2.0"]
    id: NotRequired[IdApiV1McpRequestDict | None]
    method: MethodOrStr
    params: NotRequired[dict[str, Any]]
