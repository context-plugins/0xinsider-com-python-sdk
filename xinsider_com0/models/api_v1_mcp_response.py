from __future__ import annotations

from typing import Any, Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error0_xinsider_com_mcp_api import Error0XinsiderComMcpApi, Error0XinsiderComMcpApiDict
from .unions.id import Id, IdDict


class ApiV1McpResponse(SdkBaseModel):
    jsonrpc: Literal["2.0"] = "2.0"
    id: Id | None
    result: Optional[dict[str, Any]] = UNSET
    error: Optional[Error0XinsiderComMcpApi] = UNSET


class ApiV1McpResponseDict(TypedDict):
    jsonrpc: Literal["2.0"]
    id: IdDict | None
    result: NotRequired[dict[str, Any]]
    error: NotRequired[Error0XinsiderComMcpApiDict]
