from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.content_type import ContentTypeOrStr
from .trader_export_artifact_manifest import TraderExportArtifactManifest, TraderExportArtifactManifestDict


class Artifact(SdkBaseModel):
    """Present only while status is ready: the stored object's identity, so a client can check the download it
    receives."""

    artifact_id: str
    """Stable identity for this completed export artifact; unchanged when a temporary download URL is renewed."""

    etag: str | None
    """The storage ETag of the object."""

    compressed_size_bytes: int | None
    """Bytes on the wire (gzip); file_size is the decompressed size."""

    content_type: ContentTypeOrStr
    content_encoding: Literal["gzip"] = "gzip"
    manifest: TraderExportArtifactManifest | None
    """Immutable manifest for artifacts generated with manifest support; null on historical artifacts written before
    this contract."""


class ArtifactDict(TypedDict):
    artifact_id: str
    etag: str | None
    compressed_size_bytes: int | None
    content_type: ContentTypeOrStr
    content_encoding: Literal["gzip"]
    manifest: TraderExportArtifactManifestDict | None
