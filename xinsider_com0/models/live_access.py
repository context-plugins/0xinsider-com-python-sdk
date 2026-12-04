from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LiveAccess(SdkBaseModel):
    """What live data needs, and where each credential comes from. Both need a person: an account with an active Pro
    subscription."""

    api_base_url: str
    """The production V1 base URL."""

    requirement: str
    """What a live credential needs, in one sentence."""

    api_keys_url: str
    """Where a signed-in Pro user creates a live key (oxi_sk_live_)."""

    oauth_authorization_server_metadata_url: str
    """RFC 8414 authorization server metadata, for an OAuth 2.1 grant the user approves."""

    oauth_registration_endpoint: str
    """RFC 7591 dynamic client registration for public OAuth clients."""

    pricing_url: str
    """The Pro plan."""

    auth_guide_url: str
    """The authentication walkthrough for agents."""


class LiveAccessDict(TypedDict):
    api_base_url: str
    requirement: str
    api_keys_url: str
    oauth_authorization_server_metadata_url: str
    oauth_registration_endpoint: str
    pricing_url: str
    auth_guide_url: str
