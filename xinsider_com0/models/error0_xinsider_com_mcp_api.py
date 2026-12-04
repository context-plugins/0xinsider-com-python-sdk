from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .unions.data0_xinsider_com_mcp_api import Data0XinsiderComMcpApi, Data0XinsiderComMcpApiDict


class Error0XinsiderComMcpApi(SdkBaseModel):
    code: int
    message: str
    data: OptionalNullable[Data0XinsiderComMcpApi] = UNSET
    """Optional JSON-serializable error data."""


class Error0XinsiderComMcpApiDict(TypedDict):
    code: int
    message: str
    data: NotRequired[Data0XinsiderComMcpApiDict | None]
