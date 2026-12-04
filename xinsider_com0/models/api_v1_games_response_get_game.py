from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .game import Game, GameDict
from .response_meta import ResponseMeta, ResponseMetaDict


class ApiV1GamesResponseGetGame(SdkBaseModel):
    object_: Literal["game"] = Field(default="game", alias="object")
    data: Game
    """One sports or esports game: both sides, its schedule, provider status, linked Polymarket markets and their
    available provider moneyline price states. Assembled from the same provider-first live and upcoming projections the
    site's boards use, with no request-time provider fan-out."""

    as_of: RFC3339DateTime
    """When this read assembled the catalog. Per-source vintage is on freshness."""

    meta: ResponseMeta


class ApiV1GamesResponseGetGameDict(TypedDict):
    object_: Literal["game"]
    data: GameDict
    as_of: RFC3339DateTime
    meta: ResponseMetaDict
