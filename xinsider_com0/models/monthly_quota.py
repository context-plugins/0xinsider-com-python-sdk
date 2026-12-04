from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MonthlyQuota(SdkBaseModel):
    """The monthly request quota (#16111): where the account stands against the requests the current Pro or Max plan
    includes per UTC calendar month. Reading it here spends nothing. null only when the month's count could not be read
    for this response."""

    used: int
    """Admitted requests so far this UTC calendar month."""

    limit: int
    """Requests the account's plan includes per UTC calendar month: 500,000 for Pro, 2,000,000 for Max."""

    remaining: int
    reset_at: int
    """Unix seconds: the first instant of the next UTC calendar month."""

    enforced_from: int
    """Unix seconds: from when request limit + 1 is refused for an account the quota binds."""

    binding: bool
    """Whether requests over this account's ceiling are refused right now: false before enforced_from and for an admin
    account."""

    pay_as_you_go: bool
    """Pay as you go is on: requests over the quota keep answering and bill on a monthly invoice, up to ceiling."""

    ceiling: int | None
    """The most requests this account is admitted in a UTC calendar month once enforcement has begun: limit, or four
    times limit with pay as you go on (2,000,000 for Pro). null for an admin account, which no number stops. Additive
    since 2026-09-22."""

    unavailable_reason: Literal["usage_price_reconciliation_required"] = "usage_price_reconciliation_required"
    """Why pay as you go is unavailable, or null. usage_price_reconciliation_required: the account's usage subscription
    carries a historical price whose included requests differ from its plan's, so pay as you go stays off (pay_as_you_go
    false) until billing reconciles it. Always sent since 2026-10-17."""


class MonthlyQuotaDict(TypedDict):
    used: int
    limit: int
    remaining: int
    reset_at: int
    enforced_from: int
    binding: bool
    pay_as_you_go: bool
    ceiling: int | None
    unavailable_reason: Literal["usage_price_reconciliation_required"]
