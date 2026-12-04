from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .whale_dataset_generation import WhaleDatasetGeneration, WhaleDatasetGenerationDict


class WhaleDatasetArtifactManifest(SdkBaseModel):
    manifest_version: str
    """Version of the artifact manifest contract."""

    format: Literal["ndjson"] = "ndjson"
    schema_version: Literal["whale_dataset_v1"] = "whale_dataset_v1"
    coverage: Literal["best_effort_detected_whale_alerts"] = "best_effort_detected_whale_alerts"
    generation: WhaleDatasetGeneration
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


class WhaleDatasetArtifactManifestDict(TypedDict):
    manifest_version: str
    format: Literal["ndjson"]
    schema_version: Literal["whale_dataset_v1"]
    coverage: Literal["best_effort_detected_whale_alerts"]
    generation: WhaleDatasetGenerationDict
    row_count: int
    content_size_bytes: int
    content_sha256: str
    compressed_size_bytes: int
    compressed_sha256: str
