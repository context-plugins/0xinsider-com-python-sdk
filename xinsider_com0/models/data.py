from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .entitlement import Entitlement, EntitlementDict
from .enums.credential_kind import CredentialKindOrStr


class Data(SdkBaseModel):
    user_id: int
    credential_id: int
    credential_kind: CredentialKindOrStr
    """The kind of credential that made the request: api_key is a full-access developer key, oauth_grant an OAuth access
    token, integration_key a named integration key with fixed scopes created on https://0xinsider.com/developers. Before
    integration_key was added, these keys reported oauth_grant."""

    credential_status: Literal["active"] = "active"
    """The credential is currently valid; revoked, expired or unknown credentials are rejected."""

    entitlement: Entitlement
    scopes: list[str] | None
    """The scopes an OAuth grant or integration key carries; null for full developer-key access."""


class DataDict(TypedDict):
    user_id: int
    credential_id: int
    credential_kind: CredentialKindOrStr
    credential_status: Literal["active"]
    entitlement: EntitlementDict
    scopes: list[str] | None
