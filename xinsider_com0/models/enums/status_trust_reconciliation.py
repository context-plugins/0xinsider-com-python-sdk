from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTrustReconciliation(str, Enum):
    PROVIDER_BACKED = "provider_backed"
    DB_MIRROR = "db_mirror"
    COMPUTED = "computed"
    PARTIAL = "partial"
    NOT_APPLICABLE = "not_applicable"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


StatusTrustReconciliationOrStr: TypeAlias = Annotated[
    StatusTrustReconciliation | str, open_enum_validator(StatusTrustReconciliation)
]
