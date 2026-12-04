from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExploreFacetValue(SdkBaseModel):
    value: str
    label: str
    count: int


class ExploreFacetValueDict(TypedDict):
    value: str
    label: str
    count: int
