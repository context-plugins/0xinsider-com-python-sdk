from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.coverage import CoverageOrStr
from .enums.format_trader_export_artifact_manifest import FormatTraderExportArtifactManifestOrStr
from .enums.schema_version import SchemaVersionOrStr
from .trader_export_generation import TraderExportGeneration, TraderExportGenerationDict


class TraderExportArtifactManifest(SdkBaseModel):
    manifest_version: str
    """Version of the artifact manifest contract."""

    format: FormatTraderExportArtifactManifestOrStr
    """Serialization used for the decompressed content."""

    schema_version: SchemaVersionOrStr
    """Stable schema identifier for the selected serialization."""

    coverage: CoverageOrStr
    """Sections represented by the artifact. JSON and NDJSON carry the full envelope and trades; CSV carries trade rows
    only."""

    generation: TraderExportGeneration
    row_count: int
    """Number of trade rows written."""

    content_size_bytes: int
    """Exact byte count of the decompressed content stream clients receive."""

    content_sha256: str
    """Lowercase SHA-256 of the decompressed content bytes."""

    compressed_size_bytes: int
    """Exact byte count of the gzip-compressed bytes stored by the object provider."""

    compressed_sha256: str
    """Lowercase SHA-256 of the stored gzip bytes; the multipart ETag is not used as this checksum."""


class TraderExportArtifactManifestDict(TypedDict):
    manifest_version: str
    format: FormatTraderExportArtifactManifestOrStr
    schema_version: SchemaVersionOrStr
    coverage: CoverageOrStr
    generation: TraderExportGenerationDict
    row_count: int
    content_size_bytes: int
    content_sha256: str
    compressed_size_bytes: int
    compressed_sha256: str
