from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .game import Game, GameDict
from .games_coverage import GamesCoverage, GamesCoverageDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1GamesResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[Game]
    has_more: bool
    next_cursor: Optional[str] = UNSET
    """Pass as cursor for the next page. Present only when has_more is true."""

    as_of: RFC3339DateTime
    """When this read assembled the catalog. Per-source vintage is on each game's freshness."""

    coverage: GamesCoverage
    """What this deployment covers, published with every page so a client never has to guess whether an empty list means
    no games or no coverage."""

    meta: ResponseMeta


class ApiV1GamesResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[GameDict]
    has_more: bool
    next_cursor: NotRequired[str]
    as_of: RFC3339DateTime
    coverage: GamesCoverageDict
    meta: ResponseMetaDict
