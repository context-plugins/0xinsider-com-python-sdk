from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SeriesStatus(str, Enum):
    """``ready`` when the series is served; an empty one is a wallet with no sports or esports day, or one that traded
    no sports or esports market (#30589, #30657) or trades only combos (#30637). ``pending`` when the wallet's sports
    and esports record does not carry the daily series yet: every section is empty, realized is null, and the empty
    sections never mean zero. Retry later."""

    READY = "ready"
    PENDING = "pending"

    __str__ = str.__str__


SeriesStatusOrStr: TypeAlias = Annotated[SeriesStatus | str, open_enum_validator(SeriesStatus)]
