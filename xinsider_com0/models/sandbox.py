from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Sandbox(SdkBaseModel):
    api_base_url: str
    """The sandbox V1 base URL. Every documented operation answers here with example data, except GET /api/v1/stream: a
    Server-Sent Events stream is a live connection rather than a body, so the sandbox answers it with 400."""

    first_request_url: str
    """A read to send with the key."""

    openapi_url: str
    """The OpenAPI document, served by the sandbox."""


class SandboxDict(TypedDict):
    api_base_url: str
    first_request_url: str
    openapi_url: str
