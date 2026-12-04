from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApiDiscovery(SdkBaseModel):
    api_base_url: str
    """Canonical API origin for public V1 requests."""

    docs_url: str
    """Full agent-readable API reference."""

    openapi_url: str
    """Canonical web-origin OpenAPI JSON document."""

    health_url: str
    """Unauthenticated API health endpoint."""

    authentication: Literal[
        "Bearer API key required for data endpoints; discovery (/api/v1), health, coverage (/api/v1/coverage, and its deprecated alias /api/v1/platforms), the Pick of the Day commitment ledger (/api/v1/pick-of-the-day/ledger), and the MCP handshake (initialize, ping, tools/list on /api/v1/mcp) are public. A 401 carries WWW-Authenticate with the resource_metadata URL."
    ] = "Bearer API key required for data endpoints; discovery (/api/v1), health, coverage (/api/v1/coverage, and its deprecated alias /api/v1/platforms), the Pick of the Day commitment ledger (/api/v1/pick-of-the-day/ledger), and the MCP handshake (initialize, ping, tools/list on /api/v1/mcp) are public. A 401 carries WWW-Authenticate with the resource_metadata URL."
    protected_resource_metadata_url: str
    """RFC 9728 protected-resource metadata for the API origin: the document every V1 401 names in its WWW-Authenticate
    challenge (resource, bearer_methods_supported, resource_documentation). The remote MCP server has its own document
    at /.well-known/oauth-protected-resource/api/v1/mcp."""

    authenticated_routes: list[str]
    """The complete authenticated route index: one entry per authenticated route this spec documents, in "<METHOD>
    <path>" form, not a representative subset. GET /api/v1 is the unauthenticated entrypoint an agent hits first, so it
    hands back the whole authenticated surface rather than a sample the caller would have to guess around. The example
    on GET /api/v1 is abridged for readability -- the live response returns all of them. Kept in lockstep with this spec
    by review: it is a hand-maintained const in backend/src/api_v1/discovery.rs and no automated check compares the two,
    so treat this spec as authoritative if they ever disagree."""


class ApiDiscoveryDict(TypedDict):
    api_base_url: str
    docs_url: str
    openapi_url: str
    health_url: str
    authentication: Literal[
        "Bearer API key required for data endpoints; discovery (/api/v1), health, coverage (/api/v1/coverage, and its deprecated alias /api/v1/platforms), the Pick of the Day commitment ledger (/api/v1/pick-of-the-day/ledger), and the MCP handshake (initialize, ping, tools/list on /api/v1/mcp) are public. A 401 carries WWW-Authenticate with the resource_metadata URL."
    ]
    protected_resource_metadata_url: str
    authenticated_routes: list[str]
