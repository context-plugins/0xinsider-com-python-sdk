from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import Date, RFC3339DateTime, SdkBaseModel
from .enums.pick_outcome_index import PickOutcomeIndexOrInt


class PickOfTheDayUncommittedPayload(SdkBaseModel):
    """A settled uncommitted pick's market, side and price. The same eight fields as PickOfTheDayCommitmentPayload, in
    the same key order, so a settled pick's side and price sit under payload whatever the entry's state. It is NOT a
    commitment: no hash was taken over it before the game, and it proves nothing about when the pick was made."""

    backed_price: str
    """Frozen pre-game price of the backed side, 0..1, as the plain decimal text of the stored NUMERIC at full stored
    precision, trailing zeros included -- rendered exactly as the commitment payload renders it."""

    condition_id: str
    """Provider condition id of the backed market."""

    kickoff: RFC3339DateTime | None
    """Frozen provider kickoff, UTC, literal Z; null when no kickoff was frozen. Whole seconds render exactly as the
    commitment payload does; a sub-second instant keeps its fraction rather than being truncated, since nothing here is
    hashed."""

    pick_date: Date
    """ET product day (YYYY-MM-DD)."""

    pick_outcome_index: PickOutcomeIndexOrInt
    """Index of the backed outcome within the market."""

    pick_outcome_label: str
    """Frozen display label of the backed outcome."""

    pick_rank: int
    """1-based daily slot."""

    platform: Literal["polymarket"] = "polymarket"
    """Provider platform. Always polymarket."""


class PickOfTheDayUncommittedPayloadDict(TypedDict):
    backed_price: str
    condition_id: str
    kickoff: RFC3339DateTime | None
    pick_date: Date
    pick_outcome_index: PickOutcomeIndexOrInt
    pick_outcome_label: str
    pick_rank: int
    platform: Literal["polymarket"]
