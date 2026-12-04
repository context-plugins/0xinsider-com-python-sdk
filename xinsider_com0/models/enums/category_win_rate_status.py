from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryWinRateStatus(str, Enum):
    """Why ``category_win_rate`` is present or absent: ``measured`` (rate present), ``not_enough_data`` (under the floor
    of 5 decided markets in the category), or ``unavailable`` (the market has no canonical category, or the read failed;
    retry later). Always present on this route."""

    MEASURED = "measured"
    NOT_ENOUGH_DATA = "not_enough_data"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


CategoryWinRateStatusOrStr: TypeAlias = Annotated[
    CategoryWinRateStatus | str, open_enum_validator(CategoryWinRateStatus)
]
