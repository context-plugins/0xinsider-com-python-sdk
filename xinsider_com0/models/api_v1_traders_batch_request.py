from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expand_variant_kiupkc import ExpandVariantKiupkcOrStr


class ApiV1TradersBatchRequest(SdkBaseModel):
    traders: list[str]
    """Trader identities to resolve in input order."""

    expand: Optional[list[ExpandVariantKiupkcOrStr]] = UNSET
    """Shared expand flags applied to every trader item."""


class ApiV1TradersBatchRequestDict(TypedDict):
    traders: list[str]
    expand: NotRequired[list[ExpandVariantKiupkcOrStr]]
