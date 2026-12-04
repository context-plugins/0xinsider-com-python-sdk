from __future__ import annotations

from typing import Any, Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .v1_async import V1Async, V1AsyncDict


class LargeExportPolicy(SdkBaseModel):
    mode: Literal["v1_async_export"] = "v1_async_export"
    current_internal_route: str
    v1_async: V1Async
    """Programmatic API-key-gated export routes (submit/status/download/cancel) and supported formats (json, ndjson,
    csv)."""

    direct_streaming: dict[str, Any]
    async_job: dict[str, Any]
    rate_limit: dict[str, Any]


class LargeExportPolicyDict(TypedDict):
    mode: Literal["v1_async_export"]
    current_internal_route: str
    v1_async: V1AsyncDict
    direct_streaming: dict[str, Any]
    async_job: dict[str, Any]
    rate_limit: dict[str, Any]
