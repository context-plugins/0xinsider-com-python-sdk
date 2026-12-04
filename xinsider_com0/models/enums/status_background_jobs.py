from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusBackgroundJobs(str, Enum):
    OK = "ok"
    DEGRADED = "degraded"
    DOWN = "down"
    NOT_CHECKED = "not_checked"

    __str__ = str.__str__


StatusBackgroundJobsOrStr: TypeAlias = Annotated[StatusBackgroundJobs | str, open_enum_validator(StatusBackgroundJobs)]
