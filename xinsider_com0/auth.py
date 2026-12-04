from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TypeAlias

from .core import AsyncAuthScheme, AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AuthSchemes:
    bearer_auth: AuthScheme
    oauth2: AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AsyncAuthSchemes:
    bearer_auth: AsyncAuthScheme
    oauth2: AsyncAuthScheme


Oauth2Scope: TypeAlias = Literal["read", "webhooks", "export", "usage"]
"""``read``: Read markets, traders, large trades, positions, reports, search, the event stream and every MCP tool.
``webhooks``: Create, list, verify, rotate and delete webhook endpoints. ``export``: Start, poll and download trader
exports. ``usage``: Read the caller's API usage counters."""
