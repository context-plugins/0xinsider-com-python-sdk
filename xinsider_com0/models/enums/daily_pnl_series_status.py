from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DailyPnlSeriesStatus(str, Enum):
    """``ready`` when daily_pnl_series is served; an all-zero one is a wallet with no sports or esports P&L in the
    window. ``pending`` when the wallet's sports and esports record does not carry its daily series yet, or the wallet
    is not in the 0xinsider database: daily_pnl_series is empty and never means zero. Retry later."""

    READY = "ready"
    PENDING = "pending"

    __str__ = str.__str__


DailyPnlSeriesStatusOrStr: TypeAlias = Annotated[DailyPnlSeriesStatus | str, open_enum_validator(DailyPnlSeriesStatus)]
