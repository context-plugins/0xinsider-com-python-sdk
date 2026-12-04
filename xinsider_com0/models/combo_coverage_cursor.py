from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ComboCoverageCursor(SdkBaseModel):
    contract: str
    """Indexed contract."""

    last_block: int
    seed_block: int
    seed_origin: str
    chain_finalized_block: int | None
    lag_blocks: int | None
    updated_at: RFC3339DateTime


class ComboCoverageCursorDict(TypedDict):
    contract: str
    last_block: int
    seed_block: int
    seed_origin: str
    chain_finalized_block: int | None
    lag_blocks: int | None
    updated_at: RFC3339DateTime
