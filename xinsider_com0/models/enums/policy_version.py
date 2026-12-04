from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PolicyVersion(int, Enum):
    """Identifier for the policy recorded with this authorization. It does not replace the returned max_entry_price or
    expires_at. Existing grants retain their recorded values."""

    VALUE_7 = 7
    VALUE_8 = 8

    __str__ = str.__str__


PolicyVersionOrInt: TypeAlias = Annotated[PolicyVersion | int, open_enum_validator(PolicyVersion)]
