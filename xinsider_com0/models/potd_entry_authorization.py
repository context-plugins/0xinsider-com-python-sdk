from __future__ import annotations

from typing import Literal
from uuid import UUID

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.outcome_index import OutcomeIndexOrInt
from .enums.policy_version import PolicyVersionOrInt


class PotdEntryAuthorization(SdkBaseModel):
    """Returned entry permission bound to the named market, token and outcome. Honor the immutable max_entry_price and
    expires_at, and quote a current executable book for the actual stake. The submitted order price must remain within
    the returned limit; fills may be lower. Fees are separate, and this grant does not guarantee liquidity, execution or
    positive expected value."""

    version: Literal[1] = 1
    authorization_id: UUID
    policy_version: PolicyVersionOrInt
    """Identifier for the policy recorded with this authorization. It does not replace the returned max_entry_price or
    expires_at. Existing grants retain their recorded values."""

    condition_id: str
    token_id: str
    outcome_index: OutcomeIndexOrInt
    category: str
    """Canonical sport bucket, not display_category."""

    canonical_event_id: str
    """Exact provider parent event ID, or provider event ID when no parent exists."""

    max_entry_price: str
    """Maximum authorized order price as an exact decimal string, excluding fees. Quote a current executable book for
    the actual stake and keep the submitted order price at or below this bound. Actual fills may be lower; this limit
    does not guarantee a fill or define fair probability."""

    reference_best_ask: str
    """Selected-token best ask from the recorded reference book at issuance. This is a reference quote, not the
    authorized order-price limit; use max_entry_price for that limit."""

    reference_book_hash: str
    reference_book_at: RFC3339DateTime
    issued_at: RFC3339DateTime
    expires_at: RFC3339DateTime
    """Authorization expiry timestamp. Existing grants do not extend; an expired authorization cannot authorize a new
    automated entry."""


class PotdEntryAuthorizationDict(TypedDict):
    version: Literal[1]
    authorization_id: UUID
    policy_version: PolicyVersionOrInt
    condition_id: str
    token_id: str
    outcome_index: OutcomeIndexOrInt
    category: str
    canonical_event_id: str
    max_entry_price: str
    reference_best_ask: str
    reference_book_hash: str
    reference_book_at: RFC3339DateTime
    issued_at: RFC3339DateTime
    expires_at: RFC3339DateTime
