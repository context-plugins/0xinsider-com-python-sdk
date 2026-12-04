from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .live_access import LiveAccess, LiveAccessDict
from .sandbox import Sandbox, SandboxDict


class AgentRegistration(SdkBaseModel):
    """A sandbox key and the path to live access (#13959). Nothing is stored: the key cannot be listed or revoked and
    does not expire. Register again for a new one."""

    api_key: str
    """The sandbox key. Send it as Authorization: Bearer <api_key> to the sandbox. The last 8 hex characters are a
    checksum (the first 4 bytes of SHA-256 over the rest of the key), so the sandbox can tell a mistyped key from a real
    one. It is not a secret and unlocks no production data."""

    livemode: Literal[False] = False
    """Always false: this key never reaches live data."""

    environment: Literal["sandbox"] = "sandbox"
    created_at: RFC3339DateTime
    sandbox: Sandbox
    live_access: LiveAccess
    """What live data needs, and where each credential comes from. Both need a person: an account with an active Pro
    subscription."""


class AgentRegistrationDict(TypedDict):
    api_key: str
    livemode: Literal[False]
    environment: Literal["sandbox"]
    created_at: RFC3339DateTime
    sandbox: SandboxDict
    live_access: LiveAccessDict
