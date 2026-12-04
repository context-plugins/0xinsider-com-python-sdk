from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import Date, RFC3339DateTime, SdkBaseModel
from .enums.pick_outcome_index import PickOutcomeIndexOrInt


class PickOfTheDayCommitmentPayloadV1(SdkBaseModel):
    """The frozen identity of the pick, exactly as the hash was taken over it. Served byte for byte as it was hashed --
    keys sorted by UTF-8 byte value, no insignificant whitespace -- so a verifier concatenates and hashes with nothing
    to reconstruct. Property order below is the wire order. The outcome is deliberately NOT part of it: surviving a
    corrected outcome unchanged is the case the commitment exists for. Worked example:
    {"backed_price":"0.545000","condition_id":"0xabc","kickoff":"2026-09-20T23:05:00Z","pick_date":"2026-09-20","pick_outcome_index":1,"pick_outcome_label":"Lakers","pick_rank":1,"platform":"polymarket"}
    with the nonce 000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f hashes to
    44d18fa5e2aa3a2bf3c971dcc9317c8ccbdfd5480a4773b6d8ffd5fbeeea84dc."""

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

    pick_rank: int
    """1-based daily slot."""

    platform: Literal["polymarket"] = "polymarket"
    """Provider platform. Always polymarket."""


class PickOfTheDayCommitmentPayloadV1Dict(TypedDict):
    backed_price: str
    condition_id: str
    kickoff: RFC3339DateTime
    pick_date: Date
    pick_outcome_index: PickOutcomeIndexOrInt
    pick_outcome_label: str
    pick_rank: int
    platform: Literal["polymarket"]
