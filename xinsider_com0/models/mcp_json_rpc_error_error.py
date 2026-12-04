from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .error0_xinsider_com_mcp_api import Error0XinsiderComMcpApi, Error0XinsiderComMcpApiDict
from .unions.id import Id, IdDict


class McpJsonRpcErrorError(SdkBaseModel):
    jsonrpc: Literal["2.0"] = "2.0"
    id: Id | None
    error: Error0XinsiderComMcpApi


class McpJsonRpcErrorErrorDict(TypedDict):
    jsonrpc: Literal["2.0"]
    id: IdDict | None
    error: Error0XinsiderComMcpApiDict
