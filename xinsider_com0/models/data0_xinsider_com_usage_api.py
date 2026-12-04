from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .daily_usage import DailyUsage, DailyUsageDict
from .monthly_quota import MonthlyQuota, MonthlyQuotaDict
from .rate_limit import RateLimit, RateLimitDict


class Data0XinsiderComUsageApi(SdkBaseModel):
    rate_limit: RateLimit
    daily_usage: DailyUsage
    """UTC-day usage count. Current V1 has no daily hard cap, so limit and remaining are null rather than
    synthesized."""

    monthly_quota: MonthlyQuota | None
    """The monthly request quota (#16111): where the account stands against the requests the current Pro or Max plan
    includes per UTC calendar month. Reading it here spends nothing. null only when the month's count could not be read
    for this response."""


class Data0XinsiderComUsageApiDict(TypedDict):
    rate_limit: RateLimitDict
    daily_usage: DailyUsageDict
    monthly_quota: MonthlyQuotaDict | None
