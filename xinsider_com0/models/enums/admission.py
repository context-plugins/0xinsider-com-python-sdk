from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Admission(str, Enum):
    """Echoes the opt-in admission rule a request named; omitted on a default read. When present, data, funnel,
    coverage, degraded and degradation_reasons describe that selection, not the default one."""

    MOST_HELD_48H = "most_held_48h"

    __str__ = str.__str__


AdmissionOrStr: TypeAlias = Annotated[Admission | str, open_enum_validator(Admission)]
