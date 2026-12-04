from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status0XinsiderComEventsApi(str, Enum):
    """complete: the page carries every durable event matching the filters after the cursor below the commit horizon, up
    to limit. caught_up: nothing matching after the cursor is visible below the horizon; read pending_beyond_horizon to
    tell an idle stream from held rows, and note next_cursor has still advanced to the horizon."""

    COMPLETE = "complete"
    CAUGHT_UP = "caught_up"

    __str__ = str.__str__


Status0XinsiderComEventsApiOrStr: TypeAlias = Annotated[
    Status0XinsiderComEventsApi | str, open_enum_validator(Status0XinsiderComEventsApi)
]
