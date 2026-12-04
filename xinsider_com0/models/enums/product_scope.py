from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProductScope(str, Enum):
    """The markets the file's trades and markets sections hold: sports and esports markets only
    (export_metadata.scope_note in a JSON or NDJSON file names the sections that still cover every market). Absent on a
    file written before 2026-10-22, which holds every market; a submit never reuses such a file."""

    SPORTS_ESPORTS_V1 = "sports_esports_v1"

    __str__ = str.__str__


ProductScopeOrStr: TypeAlias = Annotated[ProductScope | str, open_enum_validator(ProductScope)]
