from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import Date, RFC3339DateTime, SdkBaseModel
from .enums.pick_outcome_index import PickOutcomeIndexOrInt


class PickOfTheDayCommitmentPayloadV2(SdkBaseModel):
    """Version 2 rank-free canonical payload: sorted nine keys, unchanged string escaping, exact decimal text and
    whole-second UTC kickoff. pick_id is decimal text; version is JSON integer 2."""

    backed_price: str
    """Frozen pre-game price of the backed side, 0..1, as the plain decimal text of the stored NUMERIC at full stored
    precision, trailing zeros included. A string, never a number: a float round-trip would change the bytes and break
    the hash. Deliberately not normalized -- 0.545000 stays "0.545000"."""

    condition_id: str
    """Provider condition id of the backed market."""

    kickoff: RFC3339DateTime
    """Frozen provider kickoff, whole seconds, UTC, literal Z. Fixed precision, never a shortest-lossless rendering."""

    pick_date: Date
    """ET product day (YYYY-MM-DD)."""

    pick_outcome_index: PickOutcomeIndexOrInt
    """Index of the backed outcome within the market."""

    pick_outcome_label: str
    """Frozen display label of the backed outcome."""

    platform: Literal["polymarket"] = "polymarket"
    """Provider platform. Always polymarket."""

    pick_id: str
    """Stable pick row identity as decimal text. Never use a quality rank as identity."""

    version: Literal[2] = 2


class PickOfTheDayCommitmentPayloadV2Dict(TypedDict):
    backed_price: str
    condition_id: str
    kickoff: RFC3339DateTime
    pick_date: Date
    pick_outcome_index: PickOutcomeIndexOrInt
    pick_outcome_label: str
    platform: Literal["polymarket"]
    pick_id: str
    version: Literal[2]
