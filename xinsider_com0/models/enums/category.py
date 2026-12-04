from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Category(str, Enum):
    """Canonical sport bucket."""

    BASKETBALL = "Basketball"
    FOOTBALL = "Football"
    BASEBALL = "Baseball"
    HOCKEY = "Hockey"
    MMA = "MMA"
    BOXING = "Boxing"
    SOCCER = "Soccer"
    CRICKET = "Cricket"
    GOLF = "Golf"
    TENNIS = "Tennis"
    ESPORTS = "Esports"
    RACING = "Racing"
    TABLE_TENNIS = "Table Tennis"
    PICKLEBALL = "Pickleball"

    __str__ = str.__str__


CategoryOrStr: TypeAlias = Annotated[Category | str, open_enum_validator(Category)]
