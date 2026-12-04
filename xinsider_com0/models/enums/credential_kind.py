from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialKind(str, Enum):
    """The kind of credential that made the request: api_key is a full-access developer key, oauth_grant an OAuth access
    token, integration_key a named integration key with fixed scopes created on https://0xinsider.com/developers. Before
    integration_key was added, these keys reported oauth_grant."""

    API_KEY = "api_key"
    OAUTH_GRANT = "oauth_grant"
    INTEGRATION_KEY = "integration_key"

    __str__ = str.__str__


CredentialKindOrStr: TypeAlias = Annotated[CredentialKind | str, open_enum_validator(CredentialKind)]
