from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .whale_dataset_artifact_manifest import WhaleDatasetArtifactManifest, WhaleDatasetArtifactManifestDict


class ArtifactData(SdkBaseModel):
    """Present only while status is ready: the stored object's identity, so a client can check the download it
    receives."""

    artifact_id: str
    """Stable identity for this completed export artifact; unchanged when a temporary download URL is renewed."""

    etag: str | None
    """The storage ETag of the object."""

    compressed_size_bytes: int | None
    """Bytes on the wire (gzip); file_size is the decompressed size."""

    content_type: Literal["application/x-ndjson"] = "application/x-ndjson"
    content_encoding: Literal["gzip"] = "gzip"
    manifest: WhaleDatasetArtifactManifest | None
    """Immutable source, window, replay handoff, count and hashes of both content and gzip bytes."""


class ArtifactDataDict(TypedDict):
    artifact_id: str
    etag: str | None
    compressed_size_bytes: int | None
    content_type: Literal["application/x-ndjson"]
    content_encoding: Literal["gzip"]
    manifest: WhaleDatasetArtifactManifestDict | None
