from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .explore_market import ExploreMarket, ExploreMarketDict


class ExploreStandalone(SdkBaseModel):
    type_: Literal["standalone"] = Field(default="standalone", alias="type")
    market: ExploreMarket


class ExploreStandaloneDict(TypedDict):
    type_: Literal["standalone"]
    market: ExploreMarketDict
