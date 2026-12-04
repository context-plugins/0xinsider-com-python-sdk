from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..edge_hunter_board_response import EdgeHunterBoardResponse, EdgeHunterBoardResponseDict
from ..edge_hunter_observations_response import EdgeHunterObservationsResponse, EdgeHunterObservationsResponseDict
from ..edge_hunter_signals_response import EdgeHunterSignalsResponse, EdgeHunterSignalsResponseDict

ApiV1EdgeHunterResponse: TypeAlias = Annotated[
    EdgeHunterObservationsResponse | EdgeHunterSignalsResponse | EdgeHunterBoardResponse | Unknown,
    Field(union_mode="left_to_right"),
]

ApiV1EdgeHunterResponseDict: TypeAlias = (
    EdgeHunterObservationsResponseDict | EdgeHunterSignalsResponseDict | EdgeHunterBoardResponseDict
)
