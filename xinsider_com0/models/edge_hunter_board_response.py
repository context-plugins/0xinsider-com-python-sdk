from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .edge_hunter_board import EdgeHunterBoard, EdgeHunterBoardDict
from .edge_hunter_selection_variant_kmgtju import EdgeHunterSelectionVariantKmgtju, EdgeHunterSelectionVariantKmgtjuDict
from .response_meta import ResponseMeta, ResponseMetaDict


class EdgeHunterBoardResponse(SdkBaseModel):
    object_: Literal["edge_hunter"] = Field(default="edge_hunter", alias="object")
    data: EdgeHunterBoard
    """The full Max-only Edge Hunter board. Defaults cover all sports and esports with B grade floor, 48-hour horizon
    and at most 30 rows; common selections, legacy category, min_grade and limit narrow that projection. No pagination
    or ETag. Rows add frozen market_context discovery metadata."""

    meta: ResponseMeta
    selection: Optional[EdgeHunterSelectionVariantKmgtju] = UNSET
    """Normalized axes requested with a selector or category; omitted on an unselected default read."""


class EdgeHunterBoardResponseDict(TypedDict):
    object_: Literal["edge_hunter"]
    data: EdgeHunterBoardDict
    meta: ResponseMetaDict
    selection: NotRequired[EdgeHunterSelectionVariantKmgtjuDict]
