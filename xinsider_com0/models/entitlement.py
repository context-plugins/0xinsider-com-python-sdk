from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.paid_data_access import PaidDataAccessOrStr


class Entitlement(SdkBaseModel):
    paid_data_access: PaidDataAccessOrStr
    recovery_action: Literal["renew_subscription"] = "renew_subscription"
    """When paid data access is lapsed, the caller should renew the subscription; otherwise null."""


class EntitlementDict(TypedDict):
    paid_data_access: PaidDataAccessOrStr
    recovery_action: Literal["renew_subscription"]
