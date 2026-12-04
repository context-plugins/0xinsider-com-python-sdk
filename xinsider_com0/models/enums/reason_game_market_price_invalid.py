from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonGameMarketPriceInvalid(str, Enum):
    TEAM_CARDINALITY = "team_cardinality"
    OUTCOME_CARDINALITY = "outcome_cardinality"
    PRICE_CARDINALITY = "price_cardinality"
    NON_FINITE_PRICE = "non_finite_price"
    OUT_OF_RANGE_PRICE = "out_of_range_price"
    NON_COMPLEMENTARY_PRICES = "non_complementary_prices"
    AMBIGUOUS_IDENTITY = "ambiguous_identity"
    FINAL_IDENTITY_MISMATCH = "final_identity_mismatch"

    __str__ = str.__str__


ReasonGameMarketPriceInvalidOrStr: TypeAlias = Annotated[
    ReasonGameMarketPriceInvalid | str, open_enum_validator(ReasonGameMarketPriceInvalid)
]
