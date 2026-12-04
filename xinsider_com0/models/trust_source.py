from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.kind0_xinsider_com_markets_api import Kind0XinsiderComMarketsApiOrStr


class TrustSource(SdkBaseModel):
    """Source metadata for a trust-critical value. Providers and DB/read models own business truth; clients should not
    infer missing provider facts from titles, slugs, zeros, or empty arrays."""

    kind: Kind0XinsiderComMarketsApiOrStr
    owner: str
    """Provider, table/read-model, cache, or service that owns the value."""

    field: Optional[str] = UNSET
    """Provider field, DB column, or computed field name when applicable."""


class TrustSourceDict(TypedDict):
    kind: Kind0XinsiderComMarketsApiOrStr
    owner: str
    field: NotRequired[str]
