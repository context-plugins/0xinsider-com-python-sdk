from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NextAction(str, Enum):
    """What to do next: poll the status route after poll_after_s, follow the download route, or submit a new export.
    Published beside status so a status value added later does not strand a client."""

    POLL = "poll"
    DOWNLOAD = "download"
    RESUBMIT = "resubmit"

    __str__ = str.__str__


NextActionOrStr: TypeAlias = Annotated[NextAction | str, open_enum_validator(NextAction)]
