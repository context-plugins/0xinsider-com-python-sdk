from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Kind(str, Enum):
    """Editorial content kind."""

    LEARN = "learn"
    GLOSSARY = "glossary"
    COMPARISON = "comparison"
    RESEARCH = "research"
    STRATEGY = "strategy"

    __str__ = str.__str__


KindOrStr: TypeAlias = Annotated[Kind | str, open_enum_validator(Kind)]
