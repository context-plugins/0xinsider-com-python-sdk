from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason0XinsiderComGamesApi(str, Enum):
    OUTCOME_PRICES_MISSING = "outcome_prices_missing"
    OUTCOME_PRICE_LEG_MISSING = "outcome_price_leg_missing"
    ZERO_PRICE_SENTINEL = "zero_price_sentinel"
    DISPLAY_PRICE_PAIR_UNAVAILABLE = "display_price_pair_unavailable"
    OUTCOME_IDENTITY_UNAVAILABLE = "outcome_identity_unavailable"
    FINAL_SCORE_UNAVAILABLE = "final_score_unavailable"

    __str__ = str.__str__


Reason0XinsiderComGamesApiOrStr: TypeAlias = Annotated[
    Reason0XinsiderComGamesApi | str, open_enum_validator(Reason0XinsiderComGamesApi)
]
