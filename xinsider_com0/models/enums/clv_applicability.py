from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClvApplicability(str, Enum):
    """Whether CLV applies. A visible resolved pick published after kickoff is not_applicable."""

    APPLICABLE = "applicable"
    NOT_APPLICABLE = "not_applicable"

    __str__ = str.__str__


ClvApplicabilityOrStr: TypeAlias = Annotated[ClvApplicability | str, open_enum_validator(ClvApplicability)]
