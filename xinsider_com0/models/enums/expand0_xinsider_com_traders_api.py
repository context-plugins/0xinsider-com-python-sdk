from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Expand0XinsiderComTradersApi(str, Enum):
    STRATEGY = "strategy"
    CATEGORIES = "categories"
    QUANT_METRICS = "quant_metrics"
    TRUST = "trust"

    __str__ = str.__str__


Expand0XinsiderComTradersApiOrStr: TypeAlias = Annotated[
    Expand0XinsiderComTradersApi | str, open_enum_validator(Expand0XinsiderComTradersApi)
]
