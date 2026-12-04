from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .explore_facet_value import ExploreFacetValue, ExploreFacetValueDict


class ExploreFacets(SdkBaseModel):
    categories: list[ExploreFacetValue]
    platforms: list[ExploreFacetValue]


class ExploreFacetsDict(TypedDict):
    categories: list[ExploreFacetValueDict]
    platforms: list[ExploreFacetValueDict]
