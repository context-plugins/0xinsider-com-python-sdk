from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryWinRateStatus0XinsiderComPickOfTheDayApi(str, Enum):
    """Why ``category_win_rate`` is present or absent on a ``display_holders`` entry: ``measured`` (rate present),
    ``not_enough_data`` (the wallet is below the resolved-market floor of 5 in the category), or ``unavailable`` (the
    annotation read failed; retry later). Absent entirely on ``holders`` entries, legacy rows, and payloads predating
    the field -- absence means the roster was never annotated, not a small sample."""

    MEASURED = "measured"
    NOT_ENOUGH_DATA = "not_enough_data"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


CategoryWinRateStatus0XinsiderComPickOfTheDayApiOrStr: TypeAlias = Annotated[
    CategoryWinRateStatus0XinsiderComPickOfTheDayApi | str,
    open_enum_validator(CategoryWinRateStatus0XinsiderComPickOfTheDayApi),
]
