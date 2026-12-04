from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatTraderExportArtifactManifest(str, Enum):
    """Serialization used for the decompressed content."""

    JSON = "json"
    NDJSON = "ndjson"
    CSV = "csv"

    __str__ = str.__str__


FormatTraderExportArtifactManifestOrStr: TypeAlias = Annotated[
    FormatTraderExportArtifactManifest | str, open_enum_validator(FormatTraderExportArtifactManifest)
]
