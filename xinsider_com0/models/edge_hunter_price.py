from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.basis import BasisOrStr


class EdgeHunterPrice(SdkBaseModel):
    price: str
    """Provider probability as a decimal string. Keep its precision until display."""

    basis: BasisOrStr
    ts: str
    """Source observation clock in epoch milliseconds, represented as a string."""

    validated_at: Optional[str] = UNSET
    """Backend validation clock in epoch milliseconds. Omitted when no current-source validation is available."""


class EdgeHunterPriceDict(TypedDict):
    price: str
    basis: BasisOrStr
    ts: str
    validated_at: NotRequired[str]
