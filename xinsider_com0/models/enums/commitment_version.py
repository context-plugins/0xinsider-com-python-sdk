from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CommitmentVersion(int, Enum):
    """Explicit proof provenance: 1 retains historic eight-field canonical JSON; 2 binds stable pick_id and version
    without pick_rank."""

    VALUE_1 = 1
    VALUE_2 = 2

    __str__ = str.__str__


CommitmentVersionOrInt: TypeAlias = Annotated[CommitmentVersion | int, open_enum_validator(CommitmentVersion)]
