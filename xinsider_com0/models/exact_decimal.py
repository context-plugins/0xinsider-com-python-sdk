from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExactDecimal(SdkBaseModel):
    """A lossless decimal atom rendered from the canonical NUMERIC or provider value. The value is a decimal string and
    must be parsed with a decimal library; it is never a display string and must not be converted through a binary
    float. ``scale`` is the source decimal scale. The field is omitted when its source is unavailable."""

    value: str
    """Plain decimal text at full source precision, including a minus sign for negative values and trailing zeros when
    the source scale carries them. Parse as an arbitrary-precision decimal."""

    unit: str
    """Unit of the value, such as ``USD``, ``USD/share``, or ``shares``."""

    scale: int
    """Number of digits after the decimal point in ``value``'s source atom."""

    basis: str
    """Backend-owned source or derivation basis. Treat it as provenance, not as a display label."""


class ExactDecimalDict(TypedDict):
    value: str
    unit: str
    scale: int
    basis: str
