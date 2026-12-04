from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agent_registration import AgentRegistration, AgentRegistrationDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1AgentsRegisterResponse(SdkBaseModel):
    object_: Literal["agent_registration"] = Field(default="agent_registration", alias="object")
    data: AgentRegistration
    """A sandbox key and the path to live access (#13959). Nothing is stored: the key cannot be listed or revoked and
    does not expire. Register again for a new one."""

    meta: ResponseMeta


class ApiV1AgentsRegisterResponseDict(TypedDict):
    object_: Literal["agent_registration"]
    data: AgentRegistrationDict
    meta: ResponseMetaDict
