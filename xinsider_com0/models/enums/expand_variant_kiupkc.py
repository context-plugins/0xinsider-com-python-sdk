from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpandVariantKiupkc(str, Enum):
    STRATEGY = "strategy"
    CATEGORIES = "categories"
    QUANT_METRICS = "quant_metrics"
    TRUST = "trust"

    __str__ = str.__str__


ExpandVariantKiupkcOrStr: TypeAlias = Annotated[ExpandVariantKiupkc | str, open_enum_validator(ExpandVariantKiupkc)]
