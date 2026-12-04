from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.kind import KindOrStr


class ContentSearchResult(SdkBaseModel):
    content_id: str
    """Backend-owned stable editorial content identifier."""

    kind: KindOrStr
    """Editorial content kind."""

    slug: str
    """Backend-owned content slug."""

    title: str
    """Editorial title."""

    excerpt: str
    """Search-result excerpt."""

    url: str
    """Canonical first-party content URL."""


class ContentSearchResultDict(TypedDict):
    content_id: str
    kind: KindOrStr
    slug: str
    title: str
    excerpt: str
    url: str
