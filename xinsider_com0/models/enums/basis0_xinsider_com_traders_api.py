from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Basis0XinsiderComTradersApi(str, Enum):
    """The rule behind realized_pnl, the same basis as pnl.in_scope.basis on GET /api/v1/trader/{address}."""

    POLYMARKET_SPORTS_ESPORTS_V1 = "polymarket_sports_esports_v1"
    SPORTS_ESPORTS_SPLIT_V1 = "sports_esports_split_v1"

    __str__ = str.__str__


Basis0XinsiderComTradersApiOrStr: TypeAlias = Annotated[
    Basis0XinsiderComTradersApi | str, open_enum_validator(Basis0XinsiderComTradersApi)
]
