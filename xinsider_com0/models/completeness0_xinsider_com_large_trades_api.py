from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Completeness0XinsiderComLargeTradesApi(SdkBaseModel):
    status: Literal["best_effort"] = "best_effort"
    reason: str
    """Explains that local replay completeness can vary by market and time window."""


class Completeness0XinsiderComLargeTradesApiDict(TypedDict):
    status: Literal["best_effort"]
    reason: str
