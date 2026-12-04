from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SchemaVersion(str, Enum):
    """Stable schema identifier for the selected serialization."""

    TRADER_EXPORT_JSON_V1 = "trader-export-json-v1"
    TRADER_EXPORT_NDJSON_V1 = "trader-export-ndjson-v1"
    TRADER_EXPORT_CSV_V1 = "trader-export-csv-v1"

    __str__ = str.__str__


SchemaVersionOrStr: TypeAlias = Annotated[SchemaVersion | str, open_enum_validator(SchemaVersion)]
