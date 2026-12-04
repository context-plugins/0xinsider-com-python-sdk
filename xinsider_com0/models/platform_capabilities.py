from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PlatformCapabilities(SdkBaseModel):
    grade: Literal["supported"] = "supported"
    """Every capability the API serves reports supported. The field names a per-capability status so a client can branch
    on coverage; no other value is emitted."""

    pnl: Literal["supported"] = "supported"
    """Every capability the API serves reports supported. The field names a per-capability status so a client can branch
    on coverage; no other value is emitted."""

    strategy: Literal["supported"] = "supported"
    """Every capability the API serves reports supported. The field names a per-capability status so a client can branch
    on coverage; no other value is emitted."""

    timeline: Literal["supported"] = "supported"
    """Every capability the API serves reports supported. The field names a per-capability status so a client can branch
    on coverage; no other value is emitted."""

    large_trades: Literal["supported"] = "supported"
    """The large-trade feed. Canonical key since #16304; whale_signal is its deprecated spelling, emitted beside it with
    the same value until its sunset on 2027-02-01 (#29352)."""

    whale_signal: Literal["supported"] = "supported"
    """Deprecated spelling of large_trades, emitted beside it with the same value. Sunset 2027-02-01 (#29352): removed
    from V1 on that date; read large_trades."""

    suspicious_trades: Literal["supported"] = "supported"
    """Every capability the API serves reports supported. The field names a per-capability status so a client can branch
    on coverage; no other value is emitted."""

    insider_radar: Literal["supported"] = "supported"
    """Deprecated spelling of suspicious_trades, emitted beside it with the same value. Sunset 2027-02-01 (#29352):
    removed from V1 on that date; read suspicious_trades."""

    market_snapshot: Literal["supported"] = "supported"
    """Every capability the API serves reports supported. The field names a per-capability status so a client can branch
    on coverage; no other value is emitted."""


class PlatformCapabilitiesDict(TypedDict):
    grade: Literal["supported"]
    pnl: Literal["supported"]
    strategy: Literal["supported"]
    timeline: Literal["supported"]
    large_trades: Literal["supported"]
    whale_signal: Literal["supported"]
    suspicious_trades: Literal["supported"]
    insider_radar: Literal["supported"]
    market_snapshot: Literal["supported"]
