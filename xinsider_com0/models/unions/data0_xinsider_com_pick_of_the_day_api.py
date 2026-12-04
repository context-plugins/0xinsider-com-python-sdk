from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..pick_of_the_day import PickOfTheDay, PickOfTheDayDict
from ..pick_of_the_day_no_entitled_picks import PickOfTheDayNoEntitledPicks, PickOfTheDayNoEntitledPicksDict

Data0XinsiderComPickOfTheDayApi: TypeAlias = Annotated[
    PickOfTheDayNoEntitledPicks | PickOfTheDay | Unknown, Field(union_mode="left_to_right")
]

Data0XinsiderComPickOfTheDayApiDict: TypeAlias = PickOfTheDayNoEntitledPicksDict | PickOfTheDayDict
